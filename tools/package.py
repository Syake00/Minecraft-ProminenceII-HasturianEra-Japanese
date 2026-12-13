#!/usr/bin/env python3
"""Zip the resource pack into dist/ and overrides/config/paxi/resourcepacks/ (deterministic)."""
import zipfile, os, sys
R = sys.argv[1] if len(sys.argv) > 1 else '.'
src = os.path.join(R, 'resourcepack/ProminenceII-Japanese')
targets = [os.path.join(R, 'dist/ProminenceII-Japanese.zip'),
           os.path.join(R, 'overrides/config/paxi/resourcepacks/ProminenceII-Japanese.zip')]
files = []
for root, _, fs in os.walk(src):
    for f in fs:
        p = os.path.join(root, f); files.append((os.path.relpath(p, src).replace(os.sep, '/'), p))
files.sort()
for t in targets:
    os.makedirs(os.path.dirname(t), exist_ok=True)
    with zipfile.ZipFile(t, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for arc, p in files:
            zi = zipfile.ZipInfo(arc, date_time=(2026, 12, 13, 0, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(zi, open(p, 'rb').read())
    print(t, os.path.getsize(t), 'bytes', len(files), 'files')
