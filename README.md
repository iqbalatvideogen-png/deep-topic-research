# Deep Topic Research

> End-to-end research: papers, docs, news, books, relevant YouTube videos; builds a sourced research ledger.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Strategy and research). Version 1.3.1.

Researches a video topic for real and builds a sourced research ledger before any script is written. Runs web searches and fetches, finds primary sources (papers on arXiv, Semantic Scholar and Google Scholar, official docs, datasets, reports, books, original statements), analyses the most relevant existing YouTube videos (hook, structure, visuals, strengths and weaknesses, transcripts via yt-dlp auto-subs), and records every claim with evidence, URL, publication date, quote, confidence and status in research/ledger.md and an annotated bibliography in research/sources.md. Never fabricates sources or quotes. Use when someone says "research this topic", "find sources", "deep research for my video", "what do the papers say", "analyse competitor videos", "what are other YouTubers saying about X", or "build a research doc".

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/deep-topic-research.git ~/.claude/skills/deep-topic-research
```

Project-only install: clone into `<your-project>/.claude/skills/deep-topic-research` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `deep-topic-research` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the deep-topic-research skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  vision-transformer-research.md
references/
  search-playbook.md
scripts/
  yt_transcript.py
templates/
  ledger.md
  sources.md
  video-analysis.md
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Original skill. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
