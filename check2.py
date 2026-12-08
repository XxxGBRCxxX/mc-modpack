import json,ssl,urllib.request,urllib.parse
CTX=ssl.create_default_context(); CTX.check_hostname=False; CTX.verify_mode=ssl.CERT_NONE
UA={"User-Agent":"xplus-check/1.0"}
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=45,context=CTX))
for s in ["grimac","fastback","anti-xray","saros-money","rwc-gui-shop","open-parties-and-claims","ftb-quests-fabric","waystones","servercore","ledger","universal-graves"]:
    try:
        vs=get(f"https://api.modrinth.com/v2/project/{s}/version?game_versions=%5B%2226.1.2%22%5D&loaders=%5B%22fabric%22%5D")
    except Exception as e:
        print(f"{s:<26} ERR {e}"); continue
    if not vs: print(f"{s:<26} no fabric 26.1.2"); continue
    v=vs[0]
    deps=[(d.get('project_id'),d.get('dependency_type')) for d in v.get('dependencies',[])]
    print(f"{s:<26} {v['version_number'][:24]:<26} deps={len(deps)} {v['files'][0]['filename'][:46]}")
