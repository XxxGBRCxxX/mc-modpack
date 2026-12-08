import json,ssl,urllib.request,urllib.parse
CTX=ssl.create_default_context(); CTX.check_hostname=False; CTX.verify_mode=ssl.CERT_NONE
UA={"User-Agent":"xplus-check/1.0"}
def api(path,params=None):
    u="https://api.modrinth.com/v2/"+path
    if params: u+="?"+urllib.parse.urlencode(params)
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=45,context=CTX))
slugs=["open-parties-and-claims","ledger","textile-backup","simple-voice-chat","bluemap","chunky",
"essential-commands","sleep-warp","universal-graves","servercore","spark","worldedit","negativity",
"antixray","styled-chat","playerrevive","auditory-continued","carry-on","trade-cycling","mob-heads",
"fabric-permissions-api","kubejs","e4mc","sit","ledger-fabric","lithium","tree-harvester","veinmining",
"right-click-harvest","comforts","waystones","travelers-backpack","easy-npc","cameraoverhaul"]
for s in slugs:
    try:
        p=api(f"project/{s}")
    except Exception as e:
        print(f"{s:<26} NOT_FOUND ({str(e)[:24]})"); continue
    try:
        vs=api(f"project/{s}/version",{"game_versions":'["26.1.2"]',"loaders":'["fabric"]'})
    except Exception as e:
        vs=[]
    cs=p.get("client_side","?"); ss=p.get("server_side","?")
    tag=f"{cs}/{ss}"
    if vs:
        v=vs[0]
        print(f"{s:<26} OK   {v['version_number'][:22]:<23} {tag:<12} {v['files'][0]['filename'][:48]}")
    else:
        print(f"{s:<26} --   no 26.1.2 fabric   {tag:<12} (versions seen: {p.get('game_versions',[])[-3:]})")
