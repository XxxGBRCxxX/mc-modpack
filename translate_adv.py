import zipfile, json, os, re, sys, time, ssl, urllib.request, urllib.parse, hashlib

CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE
BASE = os.path.dirname(os.path.abspath(__file__))
DPS = os.path.join(BASE, "full", "world", "datapacks")
OUT = os.path.join(BASE, "zh_map.json")

def flat(x):
    if isinstance(x, str): return x
    if isinstance(x, dict):
        if "translate" in x: return x["translate"]
        if "text" in x: return x["text"]
        if "extra" in x: return "".join(flat(i) for i in x["extra"])
    return ""

def corpus(path):
    z = zipfile.ZipFile(path); items = {}
    for n in z.namelist():
        if "/advancement/" in n and n.endswith(".json"):
            d = json.loads(z.read(n)); disp = d.get("display") or {}
            for k in ("title", "description"):
                s = flat(disp.get(k))
                if s and s.strip(): items.setdefault(s.strip(), None)
    return items

def translate(batch):
    q = " ||| ".join(batch)
    url = ("https://api.mymemory.translated.net/get?q=%s&langpair=en|zh-CN"
           % urllib.parse.quote(q))
    for attempt in range(4):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), context=CTX, timeout=40)
            d = json.loads(r.read().decode("utf-8", "replace"))
            if d.get("responseStatus") != 200 and "responseData" not in d:
                raise RuntimeError(str(d)[:120])
            t = d["responseData"]["translatedText"]
            parts = [p.strip() for p in t.split("|||")]
            if len(parts) == len(batch):
                return parts
            raise RuntimeError("split mismatch %d/%d" % (len(parts), len(batch)))
        except Exception as e:
            last = e; time.sleep(2 + attempt * 3)
    print("  [batch fail]", str(last)[:100], file=sys.stderr)
    return [None] * len(batch)

def main():
    todo = []
    for p in ("BlazeandCave-Advancements-Pack.zip", "AdvancementsPlus-26.1.2.zip"):
        for s in corpus(os.path.join(DPS, p)):
            if s not in todo: todo.append(s)
    todo.sort(key=len)
    done = {}
    if os.path.exists(OUT):
        done = json.load(open(OUT, encoding="utf-8"))
    todo = [s for s in todo if s not in done or not done[s]]
    print("unique strings:", len(todo) + len(done), "remaining:", len(todo), flush=True)
    B = 8
    for i in range(0, len(todo), B):
        batch = todo[i:i + B]
        # keep request URL under ~1800 chars
        while len(" ||| ".join(batch)) > 1500 and len(batch) > 1:
            batch = batch[:-1]
        res = translate(batch)
        for s, t in zip(batch, res):
            if t and t != s: done[s] = t
        if i % 80 == 0:
            json.dump(done, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
            print("  progress", i, "/", len(todo), flush=True)
        time.sleep(0.15)
        todo_rest = todo[i + len(batch):]
        if len(batch) < B:
            todo = [b for b in todo if b not in done]
    json.dump(done, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print("DONE translated:", len(done), flush=True)

main()
