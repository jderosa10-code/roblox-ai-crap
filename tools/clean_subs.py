#!/usr/bin/env python3
"""Turn transcripts/raw/<id>.*.json3 captions into readable transcripts/<id>.txt.

Each output line is "[m:ss] text", merged into ~15 second chunks.
Usage (from repo root): python3 tools/clean_subs.py
"""
import glob, json, os, re

RAW, OUT, CHUNK_MS = 'transcripts/raw', 'transcripts', 15000

def pick(files):
    # prefer manual English captions over auto-generated / translated ones
    for pat in (r'\.en\.json3$', r'\.en-[A-Za-z]+\.json3$', r'\.en.*\.json3$'):
        for f in files:
            if re.search(pat, f) and '-orig' not in f:
                return f
    return files[0]

def stamp(ms):
    s = ms // 1000
    return f'{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}' if s >= 3600 else f'{s // 60}:{s % 60:02d}'

by_id = {}
for f in glob.glob(f'{RAW}/*.json3'):
    by_id.setdefault(os.path.basename(f).split('.')[0], []).append(f)

for vid, files in sorted(by_id.items()):
    data = json.load(open(pick(sorted(files)), encoding='utf-8'))
    lines, start, buf = [], None, []
    for ev in data.get('events', []):
        text = ''.join(s.get('utf8', '') for s in ev.get('segs') or []).replace('\n', ' ').strip()
        if not text:
            continue
        t = ev.get('tStartMs', 0)
        if start is None:
            start = t
        buf.append(text)
        if t - start >= CHUNK_MS:
            lines.append(f'[{stamp(start)}] ' + re.sub(r'\s+', ' ', ' '.join(buf)))
            start, buf = None, []
    if buf:
        lines.append(f'[{stamp(start)}] ' + re.sub(r'\s+', ' ', ' '.join(buf)))
    with open(f'{OUT}/{vid}.txt', 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')
    print(vid, len(lines), 'lines')
