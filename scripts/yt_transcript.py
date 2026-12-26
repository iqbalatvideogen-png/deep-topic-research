#!/usr/bin/env python3
"""Fetch YouTube subtitles (manual or auto-generated) with yt-dlp and convert them to clean text.

Usage:
  python3 yt_transcript.py URL [URL ...] [--lang en] [--out-dir research/transcripts] [--chunk 30]
  python3 yt_transcript.py --vtt existing.vtt [--out-dir DIR]     # convert a local .vtt only

For each video it writes:
  <id>.txt   clean transcript, one paragraph per --chunk seconds, no duplicates or tags
  <id>.md    same text with [mm:ss] timestamps per paragraph (for quoting hooks and structure)
  <id>.info.json  title, channel, upload date, duration, url (when yt-dlp provides them)

yt-dlp is optional: if it is not installed the script explains how to install it and exits with code 3.
No video or audio is downloaded (--skip-download). Transcripts are for analysis and notes; quote at most
short excerpts and always credit the video.
"""
import argparse
import glob
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TS = re.compile(r"(?:(\d+):)?(\d{1,2}):(\d{2})[.,](\d{3})\s*-->\s*(?:(\d+):)?(\d{1,2}):(\d{2})[.,](\d{3})")
TAG = re.compile(r"<[^>]+>")


def to_seconds(h, m, s, ms):
    return int(h or 0) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0


def parse_vtt(text):
    """Return a list of (start_seconds, line) with rolling auto-caption duplicates removed."""
    cues = []
    lines = text.replace("\r\n", "\n").split("\n")
    i = 0
    while i < len(lines):
        m = TS.search(lines[i])
        if not m:
            i += 1
            continue
        start = to_seconds(*m.groups()[:4])
        i += 1
        block = []
        while i < len(lines) and lines[i].strip() != "":
            block.append(lines[i])
            i += 1
        for raw in block:
            clean = html.unescape(TAG.sub("", raw)).strip()
            clean = re.sub(r"\s+", " ", clean)
            if clean:
                cues.append((start, clean))
    # Auto-subs repeat the previous line at the top of each new cue. Keep each line once, in order.
    out, seen_recent = [], []
    for start, line in cues:
        if line in seen_recent:
            continue
        out.append((start, line))
        seen_recent.append(line)
        if len(seen_recent) > 4:
            seen_recent.pop(0)
    return out


def chunk(cues, seconds):
    paras, cur, cur_start = [], [], None
    for start, line in cues:
        if cur_start is None:
            cur_start = start
        if start - cur_start >= seconds and cur:
            paras.append((cur_start, " ".join(cur)))
            cur, cur_start = [], start
        cur.append(line)
    if cur:
        paras.append((cur_start, " ".join(cur)))
    return paras


def fmt_ts(sec):
    sec = int(sec)
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def write_outputs(vtt_path, out_dir, stem, chunk_s, info=None):
    text = Path(vtt_path).read_text(encoding="utf-8", errors="replace")
    paras = chunk(parse_vtt(text), chunk_s)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / f"{stem}.txt").write_text("\n\n".join(p for _, p in paras) + "\n", encoding="utf-8")
    header = []
    if info:
        header = [f"# {info.get('title', stem)}", "",
                  f"- Channel: {info.get('channel') or info.get('uploader', '')}",
                  f"- Uploaded: {info.get('upload_date', '')}",
                  f"- Duration (s): {info.get('duration', '')}",
                  f"- URL: {info.get('webpage_url', '')}", ""]
    body = [f"[{fmt_ts(s)}] {p}" for s, p in paras]
    (out_dir / f"{stem}.md").write_text("\n".join(header) + ("\n" if header else "") + "\n\n".join(body) + "\n", encoding="utf-8")
    if info:
        keep = {k: info.get(k) for k in ("id", "title", "channel", "uploader", "upload_date", "duration",
                                         "view_count", "webpage_url")}
        (out_dir / f"{stem}.info.json").write_text(json.dumps(keep, indent=2), encoding="utf-8")
    words = sum(len(p.split()) for _, p in paras)
    print(f"ok  {stem}: {len(paras)} paragraphs, {words} words -> {out_dir / (stem + '.txt')}")


def ytdlp_cmd():
    exe = shutil.which("yt-dlp")
    if exe:
        return [exe]
    try:
        import yt_dlp  # noqa: F401
        return [sys.executable, "-m", "yt_dlp"]
    except ImportError:
        return None


def fetch(url, lang, out_dir, chunk_s):
    cmd = ytdlp_cmd()
    if not cmd:
        print("yt-dlp is not installed. Install with:  python3 -m pip install -U yt-dlp\n"
              "Then re-run. Without it, open the video's transcript panel manually and paste it into a .vtt/.txt.",
              file=sys.stderr)
        return 3
    with tempfile.TemporaryDirectory() as tmp:
        args = cmd + ["--skip-download", "--write-subs", "--write-auto-subs", "--sub-langs", f"{lang},{lang}-orig",
                      "--sub-format", "vtt", "--write-info-json", "--no-playlist",
                      "-o", os.path.join(tmp, "%(id)s.%(ext)s"), url]
        proc = subprocess.run(args, capture_output=True, text=True)
        vtts = sorted(glob.glob(os.path.join(tmp, "*.vtt")))
        if not vtts:
            err = proc.stderr.strip().splitlines()
            tail = "\n".join(l for l in err if "ERROR" in l)[-600:] or "\n".join(err[-3:])
            hint = ""
            if "429" in proc.stderr:
                hint = "\nHint: HTTP 429 = rate limited. Wait a few minutes, fetch fewer videos, or update yt-dlp."
            print(f"fail {url}: no '{lang}' subtitles fetched (yt-dlp exit {proc.returncode}).\n{tail}{hint}",
                  file=sys.stderr)
            return 2
        # Prefer manual subs (no '-orig'/auto marker is not reliable), so pick the shortest name first.
        vtt = sorted(vtts, key=len)[0]
        stem = Path(vtt).name.split(".")[0]
        info = None
        infos = glob.glob(os.path.join(tmp, "*.info.json"))
        if infos:
            try:
                info = json.loads(Path(infos[0]).read_text(encoding="utf-8"))
            except ValueError:
                info = None
        write_outputs(vtt, out_dir, stem, chunk_s, info)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="Fetch YouTube subtitles with yt-dlp and convert VTT to clean text.")
    ap.add_argument("urls", nargs="*", help="YouTube video URLs or ids")
    ap.add_argument("--lang", default="en", help="subtitle language code (default: en)")
    ap.add_argument("--out-dir", default="research/transcripts", help="output folder")
    ap.add_argument("--chunk", type=float, default=30.0, help="seconds per paragraph (default 30)")
    ap.add_argument("--vtt", help="convert an existing local .vtt file instead of fetching")
    a = ap.parse_args(argv)
    out_dir = Path(a.out_dir)
    if a.vtt:
        if not Path(a.vtt).is_file():
            print(f"error: {a.vtt} not found", file=sys.stderr)
            return 2
        write_outputs(a.vtt, out_dir, Path(a.vtt).name.split(".")[0], a.chunk)
        return 0
    if not a.urls:
        ap.print_help()
        return 0
    worst = 0
    for url in a.urls:
        worst = max(worst, fetch(url, a.lang, out_dir, a.chunk))
    return worst


if __name__ == "__main__":
    sys.exit(main())
