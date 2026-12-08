import json,ssl,os,urllib.request
from concurrent.futures import ThreadPoolExecutor
CTX=ssl.create_default_context(); CTX.check_hostname=False; CTX.verify_mode=ssl.CERT_NONE
UA={"User-Agent":"xplus-check/1.0"}
DEST=r"./mods-src\extra-mods"
os.makedirs(DEST,exist_ok=True)
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60,context=CTX))
def versions(slug):
    return get(f"https://api.modrinth.com/v2/project/{slug}/version?game_versions=%5B%2226.1.2%22%5D&loaders=%5B%22fabric%22%5D")
seed=["grimac","ledger","fastback","anti-xray","open-parties-and-claims","waystones","universal-graves",
      "simple-voice-chat","bluemap","chunky","styled-chat","comforts","carry-on","sit","trade-cycling",
      "mob-heads","spark","servercore","saros-money","rwc-gui-shop","easy-npc"]
seen={}   # slug -> version obj
skip={"fabric-api","fabricloader","minecraft","java"}
def add(slug,depth=0):
    if slug in seen or slug in skip or depth>2: return
    try: vs=versions(slug)
    except Exception as e:
        print("  !! no versions",slug,e); return
    if not vs: print("  !! empty",slug); return
    seen[slug]=vs[0]
    for d in vs[0].get("dependencies",[]):
        if d.get("dependency_type")!="required": continue
        pid=d.get("project_id")
        try: p=get(f"https://api.modrinth.com/v2/project/{pid}")
        except Exception: continue
        if p["slug"] in skip: continue
        print(f"    dep {slug} -> {p['slug']}")
        add(p["slug"],depth+1)
for s in seed: add(s)
print("resolved",len(seen))
def dl(item):
    slug,v=item
    f=v["files"][0]
    path=os.path.join(DEST,f["filename"])
    if os.path.exists(path): return "skip "+slug
    urllib.request.urlretrieve(f["url"],path) if False else None
    with urllib.request.urlopen(urllib.request.Request(f["url"],headers=UA),timeout=180,context=CTX) as r, open(path+".tmp","wb") as o:
        o.write(r.read())
    os.replace(path+".tmp",path)
    return "ok "+slug
with ThreadPoolExecutor(max_workers=6) as ex:
    for r in ex.map(dl,list(seen.items())): print("  ",r)
