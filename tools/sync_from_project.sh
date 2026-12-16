#!/usr/bin/env bash
# Copy the current paper and data from the Claude project's shared folder
# into this repo, so a revision can be committed. Run from the repo root.
#   tools/sync_from_project.sh [SRC]   (default SRC=/mnt/project-files/sms)
set -euo pipefail
SRC="${1:-/mnt/project-files/sms}"
cp "$SRC/paper/main.tex" "$SRC/paper/core.bib" "$SRC/paper/primary.bib" paper/
[ -f "$SRC/paper/main.pdf" ] && cp "$SRC/paper/main.pdf" paper/
mkdir -p paper/figures && cp -r "$SRC/paper/figures/." paper/figures/
cp "$SRC/screening.csv" "$SRC/extraction.csv" data/
mkdir -p data/raw && cp -r "$SRC/raw/." data/raw/
[ -d "$SRC/scripts" ] && mkdir -p scripts && cp -r "$SRC/scripts/." scripts/
git status --short
