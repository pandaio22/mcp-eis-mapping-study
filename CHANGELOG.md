# Prompt → commit log

Reconstruction index. Times are UTC (Lisbon = UTC in December).
Each prompt links to its verbatim file; each row lists the commits it produced.

| # | When | Prompt | What happened | Commits |
|---|---|---|---|---|
| 001 | 2026-12-15 23:58 | [Initial brief and RQ](prompts/001-initial-brief.md) | Claude read slides + 2 papers; proposed angles A/B/C and asked 4 questions | `0d7d7fe` |
| 002 | 2026-12-16 00:05 | [Choose a short SMS](prompts/002-choose-mapping-study.md) | Protocol defined; search (1,783 records); screening (334 → 82); classification; figure; 7-page draft | `296bcd3`, `17b7483`, `53fa61b`, `24a4cef`, `fc3a6e4` |
| 003 | 2026-12-16 23:30 | [Create history repo](prompts/003-create-history-repo.md) | This repository; conversations exported; workflow added | `adb63c4`, `abb67d3` |
| 004 | 2026-12-16 23:42 | [Fix open issues](prompts/004-fix-open-issues.md) | Sole author Rodolfo Carapau; "API gateway" keyword dropped; links on all 93 references; ACM copyright block removed; scripts saved | `9b04663`, `fa288bc` |
| 005 | 2026-12-17 00:10 | [Add primary-study filtering figure](prompts/005-flow-figure.md) | Figure 1: per-source filtering flow (TikZ), replaces the selection table; 8 pages | `e6e66b1` |
| 006 | 2026-12-17 00:15 | [Show the EC2 language filter](prompts/006-ec2-filter.md) | EC2 made visible in Figure 1 and Method (overlaps EC4 for 6 records); counts unchanged | `7caee67` |
| 007 | 2026-12-17 00:17 | [Expand acronyms at first use](prompts/007-acronyms.md) | All acronyms expanded at first use (abstract and body) | `75ad878` |
| 008 | 2026-12-17 00:25 | [RQ3: architectural qualities and tactics (Bass et al.)](prompts/008-rq3-qualities-tactics.md) | RQ3 reworded; studies re-coded with Software Architecture in Practice (4th ed.) quality attributes and tactics; new table | `fa56042` |
| 009 | 2026-12-17 00:36 | [RQ1 on Guerreiro's reference patterns; one table per RQ](prompts/009-guerreiro-patterns-tables.md) | RQ1 classified by local stdio / team remote / edge-serverless / gateway hub; 5-column table in every Results subsection; 9 pages | `cb079eb` |
| 010 | 2026-12-17 00:48 | [Remove RQ4 (research type)](prompts/010-remove-rq4.md) | RQ4, facet F6, G5 and related text removed | `39fd74e` |
| 011 | 2026-12-17 00:53 | [Ground RQ2 categories in Guerreiro's layers](prompts/011-rq2-guerreiro-layers.md) | Asked for the source of the business/infrastructure split (none existed); chose Guerreiro's slide layers on a decision card; RQ2 and Figure 2 rebuilt | `8cc0261` |
| 012 | 2026-12-17 01:00 | [Remove RQ2 (EIS components)](prompts/012-remove-rq2.md) | RQ2 removed, RQ3 renumbered RQ2; bubble figure dropped from the paper; 7 pages | `1154e10` |
| 013 | 2026-12-17 01:04 | [Replace Figure 2 with publication chronology](prompts/013-chronology-figure.md) | Layered reference figure removed; quarterly chronology by type and venue added (OpenAlex metadata); 8 pages | `371b122` |
| 014 | 2026-12-17 01:10 | [Threat to validity: databases not searched](prompts/014-threat-more-databases.md) | Selection threat: ACM DL, IEEE Xplore, SpringerLink, ScienceDirect, Google Scholar not queried directly | `d80f9fa` |
| 015 | 2026-12-17 01:13 | [Replace Acknowledgments with Provenance and AI use](prompts/015-provenance-ai-use.md) | Acknowledgments removed; Provenance and AI use section (model, repo link, benefits, improvements) | `d7e6da8` |
| manual | 2026-12-17 01:28 | Author's local edits (repo thread) | Affiliation set to SASI / Advanced Studies Diploma, IST, ULisboa; "16 December 2026" → "December 2026" (2 places) | `c20e5f5` |
| 016 | 2026-12-17 01:28 | (relayed manual edits) | Paper thread rebuilt PDF with the manual edits; one more date harmonised in Publication trends | `6bbc1fb` |
| 017 | 2026-12-18 16:43 | [CSV mapping studies to RQ1/RQ2](prompts/017-mapping-csv.md) | `data/study_mapping_rq1_rq2.csv` + `scripts/mapping_csv.py`; paper unchanged | `7878836` |
| v1.0.0 | 2026-12-18 17:05 | Release: delivered for review | Paper as of rev 017; notes in `releases/v1.0.0.md` | this commit |

## Open items from the first draft

- [ ] Spot-check classifications in `data/extraction.csv` (threats-to-validity text says the author reviewed them)
- [x] Author block: Rodolfo Carapau (rev 004; no email shown)
- [ ] Missing author lists in `paper/primary.bib`: C136, C254, C275
- [x] Drop ACM copyright block (rev 004)

## Known gaps in the record

- **Intermediate text of revs 005–014.** The paper thread overwrites `main.tex`/`main.pdf`
  in place, so only the state after rev 015 survived. Revs 005–014 are recorded as
  prompt + conversation + the data/figure/script files they produced (dated by file
  time); their text changes are all inside rev 015's diff. From now on, commit after
  each revision to keep one text snapshot per prompt.

- ~~Search/screening scripts missing~~: added in `9b04663` (`scripts/`). They were saved
  after the fact, so they may differ slightly from what ran on 16 Dec 00:05–00:16.
- Reasoning and tool calls inside the assistant sessions are not exported; only the
  visible messages are.
