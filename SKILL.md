---
name: deep-topic-research
description: "Researches a video topic for real and builds a sourced research ledger before any script is written. Runs web searches and fetches, finds primary sources (papers on arXiv, Semantic Scholar and Google Scholar, official docs, datasets, reports, books, original statements), analyses the most relevant existing YouTube videos (hook, structure, visuals, strengths and weaknesses, transcripts via yt-dlp auto-subs), and records every claim with evidence, URL, publication date, quote, confidence and status in research/ledger.md and an annotated bibliography in research/sources.md. Never fabricates sources or quotes. Use when someone says \"research this topic\", \"find sources\", \"deep research for my video\", \"what do the papers say\", \"analyse competitor videos\", \"what are other YouTubers saying about X\", or \"build a research doc\"."
---

# Deep Topic Research

Turns an approved topic into a ledger of checked claims and a map of what already exists on YouTube, so the
story and script are built on evidence. The rule: no URL opened, no claim recorded.

## When to use

- A topic is approved (or given) and the video needs facts, numbers, quotes, examples and context.
- The creator wants to know how existing videos handle the topic and where they fall short.
- A script exists but has no sources (research backwards from its claims).

## When not to use

- No topic yet: `topic-discovery`.
- Claims are collected and need adjudication (conflicts, quote checks, news labels): `source-verification`.
- Turning research into a narrative: `story-architecture`.

## Inputs

- Topic + angle + audience level (from `brief.md` or `research/topic-scorecard.md`). Ask once if missing.
- Target length (drives claim count: about 15–25 load-bearing claims per 10 minutes, 5–8 per Short).
- Niche rules if any (news: two independent sources per claim; science: peer-reviewed or primary data).
- Tools available: web search/fetch (required for real research), `yt-dlp` (optional, for transcripts).
  If web access is unavailable, stop and say so; do not research from memory.

## Workflow

1. **Research plan (≤ 1 page).** Write 5–8 key questions the video must answer, the misconceptions to test,
   the source types to hunt per question, and 3–6 YouTube videos to analyse. **Gate (research direction):**
   "These are the questions the video will answer. Add or drop any?"
2. **Orientation pass (breadth).** For each question run 2–4 searches with different phrasings (see
   `references/search-playbook.md`). Skim encyclopedic overviews only to harvest names, dates, terms and
   their citations. Encyclopedias are maps, not sources.
3. **Primary-source pass (depth).** Follow citations to the origin: the paper, dataset, official doc,
   court filing, mission page, statute, original interview. Open each with fetch. Record bibliographic
   details in `research/sources.md` immediately.
4. **Papers.** Search arXiv, Semantic Scholar and Google Scholar. Prefer review articles for consensus,
   original papers for specific results. Record venue, year, whether peer-reviewed, citation count if shown,
   and whether later work disputes it. Read the abstract, figures and conclusion at minimum; quote from the
   paper itself, not a press release.
5. **YouTube analysis.** Find the 3–6 most relevant videos (top views, most recent, and one niche expert).
   For each, get the transcript with `python3 scripts/yt_transcript.py <url> --out-dir research/transcripts`
   (or the transcript panel if yt-dlp is missing). Fill `templates/video-analysis.md`: hook (first 15 s),
   structure (timestamps of sections), visual devices, claims made (add to ledger as `to-verify`),
   strengths, weaknesses, errors, and the gap our video fills. Never copy their script or visuals.
6. **Ledger.** One row per atomic claim in `research/ledger.md` (`templates/ledger.md`):
   `id | claim | evidence | source URL | pub date | quote | confidence | status`. Quotes are verbatim and
   ≤ 40 words. Numbers keep units, scope and date ("as of 2024, in the EU").
7. **Gaps and conflicts.** List unanswered questions and conflicting sources at the bottom of the ledger.
   Run one more targeted pass for each gap. If still open, mark it `unresolved` and tell the creator.
8. **Hand-off summary.** 12 lines in `research/sources.md` top: the 3 strongest facts, the 2 best surprises,
   the main misconception, the gap in existing videos, 2 **picturable facts** (a size, distance, route,
   count or before/after pair with units that can drive a scale shock, chokepoint zoom or divergence
   opener; each tied to a ledger id), and open risks. Hand to `source-verification`.

## Method

### Source tiers (use the highest tier available)

| Tier | Examples | Use for |
|---|---|---|
| 1 Primary | original papers, datasets, official docs/specs, statutes, filings, mission data, direct statements | facts, numbers, quotes |
| 2 Expert secondary | review papers, textbooks, university pages, standards bodies, reputable reference works | consensus, context |
| 3 Quality journalism | outlets with corrections policies, named reporters, cited documents | events, reactions |
| 4 Context only | encyclopedias, blogs, forums, YouTube videos, social posts | leads to tier 1–3; never the sole source |

### Confidence and status vocabulary

- Confidence: `high` (tier 1, or 2 independent tier 2–3 agree), `medium` (one tier 2–3 source),
  `low` (tier 4 only, or sources disagree).
- Status: `to-verify` → `verified` / `disputed` / `unresolved` / `rejected`. Only `verified` claims are
  stated as fact in the script; `disputed` claims are presented as disputed.

### Search craft

- Phrase each question 3 ways: plain words, technical terms, and the opposite claim ("X is a myth").
- Use operators: `site:arxiv.org`, `site:.gov`, `site:.edu`, `filetype:pdf`, quotes for exact phrases,
  a year range for recency.
- For papers: arXiv listing search; Semantic Scholar API
  `https://api.semanticscholar.org/graph/v1/paper/search?query=<q>&fields=title,year,venue,citationCount,externalIds,url`;
  Google Scholar via the browser if allowed. Follow "cited by" for later corrections.
- For YouTube: search the topic, filter by view count and by upload date; open the transcript.
- Write the date you checked every live page; pages change.

### YouTube analysis lens (what to extract)

| Field | What to note |
|---|---|
| Hook | first 15 s: device (paradox, divergence, myth redaction, scale shock, chokepoint zoom, cold open, question, stat); seconds until the idea is on screen (our target is 3.5 s); time to first payoff |
| Pacing | average seconds between focal changes in a typical minute (our target 3.5-5 s; Shorts 1-2 s); any title cards |
| Structure | section timestamps; where the core answer lands (minute) |
| Visuals | dominant style, recurring devices, what explained best |
| Claims | every factual claim → ledger `to-verify` with the video timestamp as a lead |
| Strengths | what to match or beat |
| Weaknesses | missing steps, errors, outdated data, slow middle |
| Gap | the one thing our video will do that this one does not |

### Honesty rules

- Never write a URL you did not open in this session. Never fill a quote from memory.
- If a page is paywalled, record what is visible (abstract) and mark the claim `medium` at most.
- Keep the creator's opinion and analysis out of the ledger's `claim` column; put it in notes as `analysis`.
- If sources disagree, record both rows and link them with the same `id` suffix (`C12a`, `C12b`).

## Quality checklist

- [ ] Research plan approved (gate recorded).
- [ ] Every ledger row has a URL that was opened, a date, and a verbatim quote or data point.
- [ ] At least 60 % of load-bearing claims are tier 1–2.
- [ ] 3–6 YouTube videos analysed with hook, structure, strengths, weaknesses and gap.
- [ ] Numbers carry units, scope and "as of" dates.
- [ ] Conflicts and unresolved gaps listed at the bottom of the ledger.
- [ ] `research/sources.md` has the hand-off summary on top, including 2 picturable facts with ledger ids.

## Common mistakes

- Citing the press release, not the paper. Trace back.
- Treating a competitor video's claim as verified because it has millions of views.
- Recording paraphrases as quotes.
- Losing dates: a 2019 statistic presented as current.
- Stopping at the encyclopedia page.

## Troubleshooting

| Symptom | Fix |
|---|---|
| `yt-dlp` missing | `python3 -m pip install -U yt-dlp`; or use the video's transcript panel; the script exits 3 with this hint. |
| HTTP 429 from YouTube | Wait several minutes; fetch fewer videos; keep `--sub-langs` to one language (the script does). |
| No subtitles | Note "no transcript"; analyse by watching key timestamps; record fewer claims from it. |
| Fetch blocked or paywall | Try the DOI landing page, an author preprint, or an institutional repository; otherwise mark `medium`. |
| Too many sources, no structure | Re-sort the ledger by key question; drop claims that answer no question. |
| Sources conflict | Record both; hand to `source-verification` for adjudication. |

## Works with

Receives from `topic-discovery` and `video-explainer`. Hands off to `source-verification` (ledger),
then `story-architecture` (verified facts, misconceptions, gaps). Niche playbooks (`global-news-playbook`,
`space-astronomy-playbook`, `computer-vision-education-playbook`, `math-channel-playbook`) add niche source
lists. `youtube-publishing-kit` reuses `research/sources.md` for the description.
