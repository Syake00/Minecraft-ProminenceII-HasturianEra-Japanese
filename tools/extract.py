import zipfile, io, os, sys, json, re
src = sys.argv[1]; out = sys.argv[2]
os.makedirs(out, exist_ok=True)
LANG_RE = re.compile(r'^(?:(.*)/)?assets/([^/]+)/lang/(en_us|ja_jp)\.(json|lang)$', re.I)
records = []
def walk(zf, origin, depth=0):
    for n in zf.namelist():
        m = LANG_RE.match(n)
        if m:
            prefix, ns, lang, ext = m.group(1) or '', m.group(2), m.group(3).lower(), m.group(4)
            data = zf.read(n)
            d = os.path.join(out, origin.replace('/', '!'))
            os.makedirs(d, exist_ok=True)
            fn = (prefix.replace('/', '#') + '@' if prefix else '') + f"{ns}__{lang}.{ext}"
            open(os.path.join(d, fn), 'wb').write(data)
            records.append(dict(origin=origin, prefix=prefix, ns=ns, lang=lang, ext=ext, file=os.path.join(d, fn)))
        elif (n.endswith('.jar') or n.endswith('.zip')) and depth < 3:
            try:
                walk(zipfile.ZipFile(io.BytesIO(zf.read(n))), origin + '/' + os.path.basename(n), depth+1)
            except Exception as e:
                pass
for f in sorted(os.listdir(src)):
    p = os.path.join(src, f)
    try:
        walk(zipfile.ZipFile(p), f)
    except Exception as e:
        print('ERR', f, e)
json.dump(records, open(os.path.join(out, '_index.json'), 'w'), indent=0)
print(len(records))
