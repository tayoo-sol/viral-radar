#!/bin/bash
# Refresh Viral Radar data + push (cron-safe)
set -e
cd "$(dirname "$0")"
python3 fetch.py
git add data.json index.html fetch.py README.md refresh.sh
git commit -m "radar sweep $(date -u +%FT%TZ)" || exit 0
git push
