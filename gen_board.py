import zipfile, json, os, io, re, glob

BASE = os.path.dirname(os.path.abspath(__file__))
MODS_SRC = os.path.join(BASE, "mods-src")  # 模组源目录，自行放进来
DPS = os.path.join(BASE, "full", "world", "datapacks")
OUT = os.path.join(BASE, "board", "hgdz_board")

def adv_ids():
    ids = []
    # 原版：从 server jar 里找
    jar = os.path.join(BASE, "mcserver.jar")
    if os.path.exists(jar):
        z = zipfile.ZipFile(jar)
        for n in z.namelist():
            m = re.match(r"data/minecraft/advancement/(.+)\.json$", n)
            if m:
                ids.append(("minecraft", m.group(1)))
    for fn, ns in (("BlazeandCave-Advancements-Pack.zip", "blazeandcave"),
                   ("AdvancementsPlus-26.1.2.zip", "advancements_plus")):
        p = os.path.join(DPS, fn)
        z = zipfile.ZipFile(p)
        for n in z.namelist():
            m = re.match(r"data/([^/]+)/advancement/(.+)\.json$", n)
            if m:
                ids.append((m.group(1), m.group(2)))
    return ids

def main():
    ids = adv_ids()
    print("advancements:", len(ids))
    os.makedirs(OUT, exist_ok=True)
    for d in ("data/hgdz_board/function", "data/minecraft/tags/function"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)

    json.dump({"pack": {"description": "HGUT 计分板与排行榜 / scoreboard & leaderboard",
                        "min_format": [82, 0], "max_format": [125, 0]}},
              open(os.path.join(OUT, "pack.mcmeta"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    load = [
        "# 由 hgdz_board 数据包生成：计分板与排行榜",
        "scoreboard objectives add hg_kills playerKillCount {\"text\":\"击杀玩家\"}",
        "scoreboard objectives add hg_deaths deathCount {\"text\":\"死亡次数\"}",
        "scoreboard objectives add hg_mined minecraft.mined:minecraft.stone {\"text\":\"挖石头\"}",
        "scoreboard objectives add hg_play minecraft.custom:minecraft.play_time {\"text\":\"在线时长(刻)\"}",
        "scoreboard objectives add hg_adv dummy {\"text\":\"成就数\"}",
        "scoreboard objectives setdisplay sidebar hg_adv",
    ]
    open(os.path.join(OUT, "data/hgdz_board/function/load.mcfunction"), "w", encoding="utf-8").write("\n".join(load) + "\n")

    SLICES = 20
    slices = [[] for _ in range(SLICES)]
    for i, (ns, path) in enumerate(ids):
        item = f"{ns}:{path}"
        s = slices[i % SLICES]
        s.append(f'execute as @a[advancements={{{item}=true}},tag=!hg_adv_{i}] run scoreboard players add @s hg_adv 1')
        s.append(f'execute as @a[advancements={{{item}=true}},tag=!hg_adv_{i}] run tag @s add hg_adv_{i}')
    for k, s in enumerate(slices):
        open(os.path.join(OUT, f"data/hgdz_board/function/adv_{k:02d}.mcfunction"), "w", encoding="utf-8").write("\n".join(s) + "\n")

    tick = [
        "# 每秒轮询一批成就（共 20 批），每 15 秒切换一次侧边栏榜单",
        "scoreboard players add @a hg_adv 0",
        "execute if score #t hg_timer matches 0 run function hgdz_board:adv_00",
        "execute if score #t hg_timer matches 1 run function hgdz_board:adv_01",
        "execute if score #t hg_timer matches 2 run function hgdz_board:adv_02",
        "execute if score #t hg_timer matches 3 run function hgdz_board:adv_03",
        "execute if score #t hg_timer matches 4 run function hgdz_board:adv_04",
        "execute if score #t hg_timer matches 5 run function hgdz_board:adv_05",
        "execute if score #t hg_timer matches 6 run function hgdz_board:adv_06",
        "execute if score #t hg_timer matches 7 run function hgdz_board:adv_07",
        "execute if score #t hg_timer matches 8 run function hgdz_board:adv_08",
        "execute if score #t hg_timer matches 9 run function hgdz_board:adv_09",
        "execute if score #t hg_timer matches 10 run function hgdz_board:adv_10",
        "execute if score #t hg_timer matches 11 run function hgdz_board:adv_11",
        "execute if score #t hg_timer matches 12 run function hgdz_board:adv_12",
        "execute if score #t hg_timer matches 13 run function hgdz_board:adv_13",
        "execute if score #t hg_timer matches 14 run function hgdz_board:adv_14",
        "execute if score #t hg_timer matches 15 run function hgdz_board:adv_15",
        "execute if score #t hg_timer matches 16 run function hgdz_board:adv_16",
        "execute if score #t hg_timer matches 17 run function hgdz_board:adv_17",
        "execute if score #t hg_timer matches 18 run function hgdz_board:adv_18",
        "execute if score #t hg_timer matches 19 run function hgdz_board:adv_19",
        "scoreboard players add #t hg_timer 1",
        "execute if score #t hg_timer matches 20.. run scoreboard players set #t hg_timer 0",
    ]
    open(os.path.join(OUT, "data/hgdz_board/function/tick.mcfunction"), "w", encoding="utf-8").write("\n".join(tick) + "\n")

    json.dump({"values": ["hgdz_board:load"]}, open(os.path.join(OUT, "data/minecraft/tags/function/load.json"), "w"), indent=1)
    json.dump({"values": ["hgdz_board:tick"]}, open(os.path.join(OUT, "data/minecraft/tags/function/tick.json"), "w"), indent=1)

    zp = os.path.join(BASE, "hgdz_board.zip")
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(OUT):
            for f in files:
                p = os.path.join(root, f)
                z.write(p, os.path.relpath(p, OUT).replace("\\", "/"))
    print("zip:", zp, os.path.getsize(zp), "bytes")

main()
