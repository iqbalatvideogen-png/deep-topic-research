# Search playbook

Practical query patterns and source locations by need. Always open the page you cite. Record the access date.

## 1. Query patterns

| Need | Query shapes |
|---|---|
| Definition / mechanism | `how does <X> work`, `<X> mechanism review`, `<X> explained site:.edu` |
| Origin / history | `<X> first described`, `<X> history <year range>`, `<X> original paper` |
| Numbers | `<metric> <X> <year> statistics`, `<X> dataset`, `<agency> <X> data` |
| Consensus | `<X> review article`, `<X> meta-analysis`, `<X> systematic review` |
| Controversy | `<X> criticism`, `<X> replication`, `<X> debunked`, `<X> disputed` |
| Myth | `"<common claim>" myth`, `is it true that <claim>` |
| Recent change | `<X> <current year>`, `<X> announced`, `<X> changelog`, `<X> release notes` |
| Quotes | `"<exact phrase>"` plus the speaker name, then find the transcript or original publication |

Run each key question with at least 3 phrasings: plain, technical, opposite.

## 2. Where to look, by niche

| Niche | Primary / expert sources |
|---|---|
| Maths | original papers (arXiv math), textbooks, OEIS, university lecture notes, MathWorld for definitions |
| Space | agency mission pages and fact sheets, ephemeris services, peer-reviewed papers, observatory releases (then the paper) |
| Computer vision / AI | arXiv, Semantic Scholar, official repositories, model cards, benchmark pages with dates, conference proceedings |
| Claude Code / dev tools | official documentation, changelogs, release notes, source repositories, your own recorded runs |
| News | wire services, official statements and documents, court records, two independent outlets |
| History | primary texts in translation, archives, academic monographs, museum collections |
| Science / medicine | review articles, guidelines from professional bodies, registries, textbooks |
| Tech docs / CS | specifications, RFCs, standards bodies, official docs with version numbers, classic textbooks |
| Economics | statistical agencies, central banks, international organisations' datasets |

## 3. Paper search

- arXiv: search listing or the export API `http://export.arxiv.org/api/query?search_query=all:<terms>&max_results=20`.
  Note: arXiv preprints may not be peer-reviewed; check for a journal/conference version.
- Semantic Scholar Graph API:
  `https://api.semanticscholar.org/graph/v1/paper/search?query=<terms>&fields=title,year,venue,citationCount,externalIds,url,abstract&limit=20`.
  Use `.../paper/<id>/citations` to find later work that confirms or disputes.
- Google Scholar: through a browser only if allowed; use "Cited by" and "All versions" to find open copies.
- DOI resolution: `https://doi.org/<doi>` gives the publisher landing page.
- Read order: abstract → figures/tables → conclusion → methods (for the claim you need) → limitations.
- Record: authors, year, title, venue, peer-reviewed yes/no, DOI/arXiv id, citation count + date checked.

## 4. YouTube research

1. Search the topic; sort by relevance, then by view count, then by upload date.
2. Pick: the top-viewed video, the most recent quality video, one expert/niche video, and 1–3 others that
   take a different angle.
3. Transcript: `python3 scripts/yt_transcript.py <url> --out-dir research/transcripts` (auto-subs if no
   manual subs). Use the timestamped `.md` to locate hooks and section breaks.
4. Watch the first 60 s and every section change at 1×. Note visuals that explained best.
5. Read the top comments for confusion ("I still don't get...") and corrections. These are gaps.
6. Fill `templates/video-analysis.md`. Their claims go to the ledger as `to-verify` leads.

## 5. Freshness rules

| Content type | Recheck if older than |
|---|---|
| Breaking news | 6 hours |
| Software versions, prices, leaderboards | 30 days |
| Statistics series | latest release of that series |
| Scientific consensus | 3–5 years, or any major review since |
| History | stable, but check for new archaeology/historiography |

## 6. Stop rules

Stop the research pass when every key question has at least one tier 1–2 source, the misconceptions are
each tested, and two consecutive searches return nothing new. Record remaining gaps instead of padding.
