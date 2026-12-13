import json,os,urllib.request,zipfile,io,re,collections,concurrent.futures as cf,sys
W='/tmp/claude-0/s/267796943274/scratchpad/work'
M=json.load(open(f'{W}/merged.json'))
en,ja=M['en'],M['ja']
recs=json.load(open(f'{W}/lang/_index.json'))
missing={ns:{k for k in en[ns] if k not in ja.get(ns,{}) and en[ns][k].strip()} for ns in en}
jar_ns=collections.defaultdict(set)
for r in recs:
    if r['lang']=='en_us' and missing.get(r['ns']): jar_ns[r['origin'].split('/')[0]].add(r['ns'])
mm=json.load(open(f'{W}/modrinth_map.json'))
UA={'User-Agent':'jp-translation-tool/1.0'}
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=120).read()
os.makedirs(f'{W}/mr',exist_ok=True)
def proc(jar):
    pid=mm[jar]['project_id']
    try: vers=json.loads(get(f'https://api.modrinth.com/v2/project/{pid}/version'))
    except Exception as e: return jar,[],str(e)
    # candidates: newest few versions, prefer fabric 1.20.1 newest + newest overall + newest 1.20.1 any loader
    cands=[]
    def pick(f):
        for v in vers:
            if f(v) and v['id'] not in [c['id'] for c in cands]: cands.append(v); return
    pick(lambda v:'1.20.1' in v['game_versions'] and 'fabric' in v['loaders'])
    pick(lambda v:'1.20.1' in v['game_versions'])
    pick(lambda v:True)
    pick(lambda v:'fabric' in v['loaders'] and any(g.startswith('1.21') for g in v['game_versions']))
    out=[]
    for v in cands:
        fs=[f for f in v['files'] if f.get('primary')] or v['files'][:1]
        if not fs: continue
        try: data=get(fs[0]['url'])
        except Exception as e: continue
        res={}
        def walk(z,depth=0):
            for n in z.namelist():
                m=re.match(r'^assets/([^/]+)/lang/(en_us|ja_jp)\.json$',n)
                if m:
                    try: res.setdefault(m.group(1),{})[m.group(2)]=json.loads(z.read(n).decode('utf-8-sig'))
                    except Exception:
                        try:
                            s=re.sub(r',(\s*[}\]])',r'\1',z.read(n).decode('utf-8-sig')); res.setdefault(m.group(1),{})[m.group(2)]=json.loads(s)
                        except Exception: pass
                elif n.endswith('.jar') and depth<2:
                    try: walk(zipfile.ZipFile(io.BytesIO(z.read(n))),depth+1)
                    except Exception: pass
        try: walk(zipfile.ZipFile(io.BytesIO(data)))
        except Exception: continue
        out.append((v['version_number'],res))
    return jar,out,None
jars=[j for j in jar_ns if j in mm]
print('jars to check',len(jars),'non-modrinth',[j for j in jar_ns if j not in mm])
harv=collections.defaultdict(dict); hints=collections.defaultdict(dict)
with cf.ThreadPoolExecutor(12) as ex:
    for jar,out,err in ex.map(proc,jars):
        n=0
        for vn,res in out:
            for ns,d in res.items():
                if ns not in missing or 'ja_jp' not in d: continue
                newen=d.get('en_us',{})
                for k,v in d['ja_jp'].items():
                    if k in missing[ns] and isinstance(v,str) and k not in harv[ns]:
                        if newen.get(k)==en[ns][k] or (not newen and False):
                            harv[ns][k]=v; n+=1
                        elif k not in hints[ns]:
                            hints[ns][k]={'ja':v,'en_then':newen.get(k)}
        if n: print(jar,n)
json.dump(harv,open(f'{W}/harvest_mr.json','w'),ensure_ascii=False,indent=0)
json.dump(hints,open(f'{W}/hints_mr.json','w'),ensure_ascii=False,indent=0)
print('total harvested',sum(len(v) for v in harv.values()),'hints',sum(len(v) for v in hints.values()))
