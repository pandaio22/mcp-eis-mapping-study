# Recording revisions

Goal: one commit per revision, with the prompt that caused it logged next to it.

## Each time you ask for a change in the paper thread

1. **Ask for the change** in the "Shape MCP enterprise integration paper" thread as usual.
   It writes to the project folder (`/mnt/project-files/sms/`).
2. **Ask for it to be committed.** Paste this into the *repo* thread (or any new thread
   that has this repo attached — it is saved to the project):

   > Commit the latest paper revision. My prompt was: "<paste your prompt>".

   The assistant then:
   - adds `prompts/NNN-<slug>.md` with your prompt verbatim, date and a one-line outcome;
   - runs `tools/sync_from_project.sh` to copy the paper and data in;
   - re-exports the paper thread to `sessions/` (`.json` + `tools/render_session.py`);
   - commits with message `rev NNN: <summary>` and a `Prompt: prompts/NNN-…md` trailer;
   - appends a row to `CHANGELOG.md` and pushes to `main`.

3. **Your own edits** (e.g. in Overleaf): download the source, replace files under
   `paper/`, and commit with `manual: <what you changed>`, or send the zip to the repo
   thread and ask it to commit it as a manual revision.

## Conventions

- Commit subjects: `rev NNN:` (prompt-driven), `manual:` (author edits), `data:`, `docs:`.
- Every `rev` commit has a trailer `Prompt: prompts/NNN-….md`.
- `paper/main.pdf` is committed with each revision so versions can be compared visually.
- Tag the submitted version: `git tag submitted-2026-12-18`.
- Useful: `git log --follow -p paper/main.tex`, `git diff <tag> -- paper/main.tex`.
