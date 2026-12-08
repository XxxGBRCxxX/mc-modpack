# -*- coding: utf-8 -*-
"""Install MC 26.1.2 + Fabric 0.19.3 + XPlus v7.1.2 modpack into PCL versions dir."""
import json, os, ssl, sys, zipfile, urllib.request, hashlib, threading
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = r"D:\Games\PCL"
LIB = os.path.join(ROOT, "libraries")
ASSETS = os.path.join(ROOT, "assets")
VER = os.path.join(ROOT, "versions", "XPlus 26.1.2")
WORK = r"./mods-src"
CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE
UA = {"User-Agent": "Mozilla/5.0"}

lock = threading.Lock()
done = [0, 0]

def fetch(url, path, sha1=None, size=None):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path) and (size is None or os.path.getsize(path) == size):
        return "skip"
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120, context=CTX) as r, open(path + ".tmp", "wb") as f:
                while True:
                    b = r.read(262144)
                    if not b: break
                    f.write(b)
            if sha1 and hashlib.sha1(open(path + ".tmp", "rb").read()).hexdigest() != sha1:
                os.remove(path + ".tmp"); continue
            os.replace(path + ".tmp", path)
            return "ok"
        except Exception as e:
            if attempt == 3:
                return "ERR " + str(e)[:80]
    return "ERR hash"

def path_for(name):
    parts = name.split(":")
    group, art, ver = parts[0], parts[1], parts[2]
    cls = parts[3] if len(parts) > 3 else None
    fn = f"{art}-{ver}" + (f"-{cls}" if cls else "") + ".jar"
    return os.path.join(LIB, *group.split("."), art, ver, fn)

def allowed(lib):
    rules = lib.get("rules")
    if not rules: return True
    ok = False
    for r in rules:
        os_ = r.get("os", {})
        if os_ and os_.get("name") not in ("windows",): 
            match=False
        else:
            match=True
        if match: ok = r["action"] == "allow"
    return ok

def main():
    vanilla = json.load(open(os.path.join(WORK, "26.1.2.json"), encoding="utf-8"))
    fabric = json.load(open(os.path.join(WORK, "fabric-profile.json"), encoding="utf-8"))
    os.makedirs(VER, exist_ok=True)

    jobs = []
    # client jar
    c = vanilla["downloads"]["client"]
    jobs.append((c["url"], os.path.join(VER, "XPlus 26.1.2.jar"), c["sha1"], c["size"]))
    # libraries
    for lib in vanilla["libraries"] + fabric["libraries"]:
        if not allowed(lib): continue
        d = lib.get("downloads", {}).get("artifact")
        if not d: continue
        jobs.append((d["url"], path_for(lib["name"]), d.get("sha1"), d.get("size")))
    # asset index
    ai = vanilla["assetIndex"]
    jobs.append((ai["url"], os.path.join(ASSETS, "indexes", ai["id"] + ".json"), ai.get("sha1"), ai.get("size")))

    s = len(jobs)
    print(f"phase1: {s} files", flush=True)
    with ThreadPoolExecutor(max_workers=16) as ex:
        futs = [ex.submit(fetch, *j) for j in jobs]
        for i, f in enumerate(as_completed(futs), 1):
            r = f.result()
            if r.startswith("ERR"): print("  ", r, flush=True)
            if i % 20 == 0: print(f"  {i}/{s}", flush=True)

    # assets objects
    idx = json.load(open(os.path.join(ASSETS, "indexes", ai["id"] + ".json"), encoding="utf-8"))
    objs = idx["objects"]
    total = len(objs)
    print(f"phase2: assets {total} objects", flush=True)
    items = []
    for k, v in objs.items():
        h = v["hash"]; p = os.path.join(ASSETS, "objects", h[:2], h)
        if os.path.exists(p) and os.path.getsize(p) == v["size"]: continue
        items.append((f"https://resources.download.minecraft.net/{h[:2]}/{h}", p, h, v["size"]))
    print(f"  missing {len(items)}", flush=True)
    n = [0]
    def one(j):
        r = fetch(*j)
        with lock:
            n[0] += 1
            if n[0] % 200 == 0: print(f"  {n[0]}/{len(items)}", flush=True)
        return r
    with ThreadPoolExecutor(max_workers=24) as ex:
        errs = [f.result() for f in as_completed([ex.submit(one, j) for j in items])]
    bad = [e for e in errs if e.startswith("ERR")]
    print("assets errors", len(bad), bad[:3], flush=True)

    # modpack files
    print("phase3: modpack", flush=True)
    z = zipfile.ZipFile(os.path.join(WORK, "xplus.mrpack"))
    midx = json.loads(z.read("modrinth.index.json"))
    mj = [(f["downloads"][0], os.path.join(VER, *f["path"].split("/")), f["hashes"]["sha1"], f["fileSize"]) for f in midx["files"]]
    with ThreadPoolExecutor(max_workers=8) as ex:
        res = [f.result() for f in as_completed([ex.submit(fetch, *j) for j in mj])]
    print("modpack errors", [r for r in res if r.startswith("ERR")][:5], flush=True)

    # merged version json
    libs = []
    seen = set()
    for lib in vanilla["libraries"] + fabric["libraries"]:
        if lib["name"] in seen: continue
        seen.add(lib["name"]); libs.append(lib)
    out = dict(vanilla)
    out["id"] = "XPlus 26.1.2"
    out["mainClass"] = fabric["mainClass"]
    out["libraries"] = libs
    out["arguments"] = {
        "game": vanilla.get("arguments", {}).get("game", []) + fabric.get("arguments", {}).get("game", []),
        "jvm": vanilla.get("arguments", {}).get("jvm", []) + fabric.get("arguments", {}).get("jvm", []),
    }
    out.pop("inheritsFrom", None)
    out.pop("jar", None)
    with open(os.path.join(VER, "XPlus 26.1.2.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("json written", len(json.dumps(out)), flush=True)
    print("DONE", flush=True)

main()
