# Exposing Enterprise Information Systems to Agentic Workflows over the Model Context Protocol: A Systematic Mapping Study

**Author:** Rodolfo Carapau
Seminar on Advanced Information Systems (SASI), Advanced Studies Diploma in Computer
Science and Engineering, Instituto Superior Técnico, Universidade de Lisboa.
ACM `acmart` sigconf (no ACM copyright block), ≤ 10 pages (currently 8), due 18 Dec 2026 23:59 (Lisbon).

> *What architectural integration patterns are used to expose enterprise services to
> agentic workflows over MCP, and which architectural qualities do they address?*

- **RQ1:** Which integration patterns are used to expose enterprise services over MCP?
  Classified against the four reference deployments of S. Guerreiro's MCP lecture
  (local stdio, team remote service, edge/serverless, gateway hub), plus server-design
  patterns found in the studies (e.g. wrapper/adapter).
- **RQ2:** Which architectural qualities do the studies address, and with which tactics?
  Quality attributes and tactics as defined in Bass, Clements & Kazman,
  *Software Architecture in Practice* (4th ed.).

**In numbers:** 1,783 unique records from arXiv, OpenAlex and Semantic Scholar →
334 with MCP in the title → **82 primary studies**. Gateway hub 41 (50%), team remote
service 28 (34%). Security is addressed by 49 studies, integrability by 32, performance by 17.

This repository lets anyone **reconstruct how the paper was made**: every prompt the
author gave the AI assistant (Claude), the full conversations, the raw search data, the
screening and classification decisions, the scripts, and every revision of the LaTeX
source, each as a commit.

## Paper structure

1. Introduction (RQ1, RQ2) · 2. Background (MCP; quality attributes and tactics; related
secondary studies) · 3. Research method (Figure 1: primary-study filtering process) ·
4. Results (Table: RQ1 patterns; Table: RQ2 quality attributes and tactics) ·
5. Discussion (Figure 2: publication trends by type and venue; architectural reading;
gaps G1 synchronous bias, G2 mission-critical environments) · 6. Threats to validity ·
7. Conclusion · Provenance and AI use.

## Layout

| Path | Contents |
|---|---|
| `paper/main.tex`, `paper/main.pdf` | LaTeX source and compiled PDF |
| `paper/core.bib`, `paper/primary.bib` | Background references; primary studies (all with links) |
| `paper/figures/flow.tex` | Figure 1, filtering process (TikZ) |
| `paper/figures/chrono.pdf` | Figure 2, chronological distribution by publication type and venue |
| `paper/figures/bubble.*` | Pattern × component bubble chart; no longer used (RQ2 on EIS components was removed in rev 012), kept for history |
| `data/raw/` | Search results as retrieved: `arxiv_mcp.xml` (arXiv API), `records.json` (1,783 merged records), `candidates.json`, `screen_pool.json` (334-record pool, with publication metadata) |
| `data/screening.csv` | Include/exclude decision and criterion (IC/EC) for each pool record |
| `data/extraction.csv` | Classification of the 82 studies. Used by the paper: `deployment` (RQ1 reference pattern), `patterns` (server-design patterns), `quality_attributes`, `tactics` (RQ2). Columns from earlier RQs that were removed (`backend_EIS`, `infra_EIS`, `concerns`, `research_type`) are kept for traceability |
| `data/study_mapping_rq1_rq2.csv` | One row per study: paper reference number, RQ1 reference pattern and additional patterns, RQ2 quality attributes and tactics (rev 017) |
| `scripts/` | What the assistant ran: `search.py`, `search2.py` (API queries), `filter.py`, `screen.py`, `authors.py`, `classify.py`, `qa_tactics.py` (RQ2 re-coding), `tables.py` (Results tables), `pubmeta.py`, `chrono.py` (Figure 2), `bib_fig.py` (bibliography), `mapping_csv.py` (RQ1/RQ2 mapping CSV), `rq2_layers.py`, `bubble2.py` (removed RQ2) |
| `prompts/` | Each author prompt, verbatim, numbered 001–017 (manual edits logged in CHANGELOG), with date and outcome |
| `sessions/` | Full conversation exports (`.json` verbatim, `.md` rendered) |
| `sources/` | Reference material supplied by the author (listed, PDFs not committed) |
| `CHANGELOG.md` | Prompt → commit log: the reconstruction index, open items, known gaps |
| `WORKFLOW.md` | How to record future revisions |
| `tools/` | `render_session.py` (JSON → Markdown), `sync_from_project.sh` (copy files from the Claude project folder) |

## How the paper evolved

| Revisions | Change |
|---|---|
| 001–002 | Brief and RQ; choice of a short systematic mapping study; search, screening, classification, 7-page first draft |
| 004 | Author, keywords, links on all references, ACM copyright block removed |
| 005–007 | Filtering-process figure, EC2 made visible, acronyms expanded |
| 008–009 | RQ on quality attributes and tactics (Bass et al.); RQ1 on Guerreiro's reference patterns; one table per RQ |
| 010–012 | RQ4 (research type) removed; RQ2 (EIS components) re-grounded, then removed; old RQ3 becomes RQ2 |
| 013–015 | Chronology figure; extra threat to validity (databases not searched); Provenance and AI use section |
| manual, 016 | Author's affiliation and date edits; PDF rebuilt |
| 017 | CSV mapping each study to its RQ1 and RQ2 categories |

Details per revision in `CHANGELOG.md`.

## Reading the history

Start with `CHANGELOG.md`, then `git log --reverse --format='%ad %s' --date=iso`.
Commits carry the **author date of when each change was actually made** in the Claude
session (15–17 Dec 2026); the committer date is when it was imported here. Text changes
of revisions 005–014 are all inside rev 015's diff, because only the final `main.tex`
of that period was preserved (see "Known gaps" in `CHANGELOG.md`).

## Building

Upload `paper/` to Overleaf, or run `latexmk -pdf main.tex` inside `paper/` with a TeX
Live that includes `acmart` and TikZ.

## Provenance and AI use

The literature search, screening, classification, tables, figures and LaTeX drafts were
produced by Claude Opus 5.5 (Anthropic), used through Claude Code in a Claude project,
under the author's direction. The author set the topic, research questions, reference
frameworks and structure, and reviewed every revision. Screening and classification were
done from titles and abstracts by a single reviewer and **should be spot-checked by the
author**; that review, when done, should be its own commit.
