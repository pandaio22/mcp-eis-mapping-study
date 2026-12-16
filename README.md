# MCP × Enterprise Information Systems — a Systematic Mapping Study

Paper for the **SASI** course (Advanced Topics on Information Systems), CS doctorate.
ACM `acmart` sigconf, ≤ 10 pages, due 18 Dec 2026 23:59 (Lisbon).

> *What architectural integration patterns and EIS components are used to expose
> enterprise services to agentic workflows over MCP?*

This repository is meant to let anyone **reconstruct how the paper was made**:
every prompt the author gave the AI assistant (Claude), the full conversations,
the raw search data, the screening and classification decisions, and every
revision of the LaTeX source, each as a commit.

## Layout

| Path | Contents |
|---|---|
| `paper/` | `main.tex`, `core.bib` (background refs), `primary.bib` (the 82 primary studies), `figures/`, compiled `main.pdf` |
| `data/raw/` | Search results as retrieved: `arxiv_mcp.xml` (arXiv API), `records.json` (all 1,783 merged records), `candidates.json`, `screen_pool.json` (334 MCP-in-title records) |
| `data/screening.csv` | Include/exclude decision and reason for each pool record |
| `data/extraction.csv` | Classification of the 82 included studies (pattern, deployment, EIS components, concerns, research type, domain) |
| `prompts/` | Each author prompt, verbatim, numbered, with date and outcome |
| `sessions/` | Full conversation exports (`.json` verbatim, `.md` rendered) |
| `sources/` | What reference material was supplied (PDFs not committed) |
| `CHANGELOG.md` | Prompt → commit log: the reconstruction index |
| `WORKFLOW.md` | How to record future revisions |
| `scripts/` | Search (`search.py`, `search2.py`), filtering, screening, author lookup, classification and bib/figure generation scripts used by the assistant |
| `tools/` | `render_session.py` (JSON → Markdown), `sync_from_project.sh` (copy files from the Claude project folder) |

## Reading the history

Start with `CHANGELOG.md`, then `git log --reverse --format='%ad %s' --date=iso`.
Commits that seed the repo carry the **author date of when each file was actually
produced** in the Claude session (15–16 Dec 2026); the committer date is when it
was imported here.

## Building

Upload `paper/` to Overleaf (or run `latexmk -pdf main.tex` inside `paper/` with a
TeX Live that includes `acmart`).

## Provenance and AI use

The literature search, screening, classification and first draft were produced
by Claude (Anthropic) under the author's direction, in a Claude project. Screening
and classification were done from titles and abstracts and **must be spot-checked
by the author**; that review, when done, should be its own commit.
The scripts that queried the APIs and computed the counts are in `scripts/`.
