# Prompt → commit log

Reconstruction index. Times are UTC (Lisbon = UTC in December).
Each prompt links to its verbatim file; each row lists the commits it produced.

| # | When | Prompt | What happened | Commits |
|---|---|---|---|---|
| 001 | 2026-12-15 23:58 | [Initial brief and RQ](prompts/001-initial-brief.md) | Claude read slides + 2 papers; proposed angles A/B/C and asked 4 questions | `0d7d7fe` |
| 002 | 2026-12-16 00:05 | [Choose a short SMS](prompts/002-choose-mapping-study.md) | Protocol defined; search (1,783 records); screening (334 → 82); classification; figure; 7-page draft | `296bcd3`, `17b7483`, `53fa61b`, `24a4cef`, `fc3a6e4` |
| 003 | 2026-12-16 23:30 | [Create history repo](prompts/003-create-history-repo.md) | This repository; conversations exported; workflow added | `adb63c4`, `abb67d3` |
| 004 | 2026-12-16 23:42 | [Fix open issues](prompts/004-fix-open-issues.md) | Sole author Rodolfo Carapau; "API gateway" keyword dropped; links on all 93 references; ACM copyright block removed; scripts saved | `9b04663`, `fa288bc` |

## Open items from the first draft

- [ ] Spot-check classifications in `data/extraction.csv` (threats-to-validity text says the author reviewed them)
- [x] Author block: Rodolfo Carapau (rev 004; no email shown)
- [ ] Missing author lists in `paper/primary.bib`: C136, C254, C275
- [x] Drop ACM copyright block (rev 004)

## Known gaps in the record

- ~~Search/screening scripts missing~~: added in `9b04663` (`scripts/`). They were saved
  after the fact, so they may differ slightly from what ran on 16 Dec 00:05–00:16.
- Reasoning and tool calls inside the assistant sessions are not exported; only the
  visible messages are.
