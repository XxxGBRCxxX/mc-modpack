import json, ssl, urllib.request, urllib.parse, sys
CTX = ssl.create_default_context(); CTX.check_hostname=False; CTX.verify_mode=ssl.CERT_NONE
UA = {"User-Agent":"mc-setup/1.0 (local)"}
def get(url):
    r = urllib.request.Request(url, headers=UA)
    return json.load(urllib.request.urlopen(r, timeout=40, context=CTX))
if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "versions":
        slug = sys.argv[2]; gv = sys.argv[3]; ld = sys.argv[4]
        q = urllib.parse.urlencode({"game_versions": json.dumps([gv]), "loaders": json.dumps([ld])})
        d = get(f"https://api.modrinth.com/v2/project/{slug}/version?{q}")
        for v in d[:8]:
            f = v["files"][0]
            print(v["version_number"], "|", v["version_type"], "|", f["filename"], "|", round(f["size"]/1048576,1), "MB", "|", f["url"])
    elif cmd == "project":
        d = get(f"https://api.modrinth.com/v2/project/{sys.argv[2]}")
        print(d["title"], "|", d["id"], "|", d["game_versions"][-6:], "|", d["loaders"])
