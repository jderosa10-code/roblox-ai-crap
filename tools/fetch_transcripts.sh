#!/usr/bin/env bash
# Run this ON YOUR OWN COMPUTER from the repo root (YouTube blocks cloud servers).
# Needs yt-dlp: https://github.com/yt-dlp/yt-dlp#installation  (pip install -U yt-dlp)
# Downloads English captions + descriptions only (no video), ~a few MB total.
set -euo pipefail
yt-dlp --skip-download --ignore-errors \
  --write-auto-subs --write-subs --sub-langs "en.*,en" --sub-format json3 \
  --write-description \
  --sleep-requests 1 --sleep-subtitles 2 \
  --download-archive transcripts/raw/.archive.txt \
  -o "transcripts/raw/%(id)s.%(ext)s" \
  "https://www.youtube.com/@yorusdevs/videos" \
  "https://www.youtube.com/@yorusdevs/shorts"
echo "Done. Now: git add transcripts/raw && git commit -m 'Add raw transcripts' && git push"
