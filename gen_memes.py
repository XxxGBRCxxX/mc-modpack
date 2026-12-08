import json, os, pathlib, random, zipfile, collections

ROOT = pathlib.Path(r"./mods-src\memes")

MEMES = """
奥利给 蚌埠住了 耗子尾汁 鸡你太美 退退退 尊嘟假嘟 挖呀挖 芭比Q了 老六 蓝瘦香菇
雨女无瓜 柠檬精 我太难了 泰裤辣 栓Q city不city yyds 绝绝子 天选打工人 emo了
破防 社死 真香 逆天 离谱 典中典 你是我的神 显眼包 搭子 硬控
水灵灵 松弛感 已老实求放过 没苦硬吃 班味 偷感 锦鲤 早八 电子榨菜 吃瓜
反转 社牛 社恐 泪目 爷青回 战五渣 大聪明 你礼貌吗 卷王 鸽王
老铁 666 秀儿 上头 手滑 电子木鱼 摇人 干饭 摸鱼 内卷
躺平 摆烂 抽象 孤勇者 蒜鸟 听我说谢谢你 格局打开 人类高质量 耗材 代码搬运工
你人还怪好嘞 命运的齿轮 遥遥领先 请选择你的英雄 我要验牌 小丑竟是我自己 急了 绷不住了 把把C 下饭
菜就多练 主打一个 很难不支持 笑不活了 什么水平 就这 安排上了 赢麻了 输麻了 我不理解
我裂开了 心态崩了 电子包浆 赛博朋克 魔法打败魔法 人在塔在 开摆 莽就完了 稳如老狗 好活儿当赏
你行你上 家人们谁懂啊 你礼貌吗 这波不亏 直接裂开 我是真的会谢 离谱他妈开门 笑不活了 谢谢老板 我悟了
挖三填一 火柴盒 落地水 船飞 床炸 村民涨价 卡墙里 掉虚空 苦力怕背刺 刷铁机
钻石镐耐久 圆石房子 土屋 跳劈 盾反 末影人偷方块 僵尸围城 地狱交通 附魔火焰附加 钓鱼钓到靴子
挖到基岩 铁傀儡挡路 骷髅射队友 蝙蝠糊脸 幻翼夜袭 溺尸断船 蠹虫拆迁 潜影贝弹牙 恶魂火球 劫掠夜
红石炸家 TNT连锁 岩浆游泳 水桶救命 洞穴回声 钻石就在脚下 满背包石头 找不到回家的路 迷路的矿洞 黑漆漆的洞
一格深坑 摔成半血 打铁傀儡 惹猪灵 摸鱼被抓 上班摸鱼 下班冲刺 上课打瞌睡 熬夜挖矿 通宵毕业
开局一把镐 装备全靠捡 贫民窟玩家 硬核生存 极限操作 一发入魂 反向一搏 一步到位 神之一手 手速惊人
脑回路清奇 脑洞大开 人间清醒 无情的挖矿机器 采集狂魔 强迫症晚期 图纸党 拆迁办 建筑师之魂 装修大师
爱心提示 温馨提示 友情出演 本色出演 被迫营业 强制执行 一切照旧 万恶之源 从零开始 从入门到放弃
第一次挖矿 第一次摔死 第一次被炸 第一次进末地 第一次见到龙 第一次打凋灵 第一次钓鱼 第一次种田 第一次驯狼 第一次骑猪
全村希望 全村骄傲 全村最勇 村长亲自下场 村口大爷 村口情报站 隔壁老王 楼上邻居 楼下阿姨 物业上门
早饭没吃 午饭泡面 晚饭自己做 深夜加餐 干饭魂 干饭王 干饭人干饭魂 饿了三天 撑到走不动 吃嘛嘛香
雨天挖矿 雪地裸奔 沙漠迷路 丛林探险 海底漫步 高空走钢丝 深夜副本 单挑末影人 群殴苦力怕 遛苦力怕
背包满了 存档没保存 断电了 蓝屏了 手抖了 眼花了 看错了 点错了 走神了 睡着了
鼠标点冒烟 键盘敲烂 显示器烧屏 风扇哀嚎 CPU冒烟 显卡流泪 网线被拔 服务器重启 掉线三秒 复活点见
""".split()

ACTIONS = [
    ("挖穿一块圆石", {"type": "mine", "block": "minecraft:cobblestone"}, "minecraft:cobblestone"),
    ("挖掉一块泥土", {"type": "mine", "block": "minecraft:dirt"}, "minecraft:dirt"),
    ("挖到一块煤矿", {"type": "mine", "block": "minecraft:coal_ore"}, "minecraft:coal_ore"),
    ("挖到一块铁矿", {"type": "mine", "block": "minecraft:iron_ore"}, "minecraft:iron_ore"),
    ("挖到一块金矿", {"type": "mine", "block": "minecraft:gold_ore"}, "minecraft:gold_ore"),
    ("挖到一块钻石矿", {"type": "mine", "block": "minecraft:diamond_ore"}, "minecraft:diamond_ore"),
    ("挖到一块深层钻石", {"type": "mine", "block": "minecraft:deepslate_diamond_ore"}, "minecraft:diamond_ore"),
    ("挖到一块远古残骸", {"type": "mine", "block": "minecraft:ancient_debris"}, "minecraft:ancient_debris"),
    ("挖掉一块黑曜石", {"type": "mine", "block": "minecraft:obsidian"}, "minecraft:obsidian"),
    ("挖到一块下界石英矿", {"type": "mine", "block": "minecraft:nether_quartz_ore"}, "minecraft:quartz"),
    ("砍下一根橡木原木", {"type": "mine", "block": "minecraft:oak_log"}, "minecraft:oak_log"),
    ("砍下一根白桦原木", {"type": "mine", "block": "minecraft:birch_log"}, "minecraft:birch_log"),
    ("挖掉一块砂砾", {"type": "mine", "block": "minecraft:gravel"}, "minecraft:gravel"),
    ("挖掉一块沙子", {"type": "mine", "block": "minecraft:sand"}, "minecraft:sand"),
    ("挖掉一块草方块", {"type": "mine", "block": "minecraft:grass_block"}, "minecraft:grass_block"),
    ("挖掉一块下界岩", {"type": "mine", "block": "minecraft:netherrack"}, "minecraft:netherrack"),
    ("挖掉一块灵魂沙", {"type": "mine", "block": "minecraft:soul_sand"}, "minecraft:soul_sand"),
    ("挖掉一块西瓜", {"type": "mine", "block": "minecraft:melon"}, "minecraft:melon"),
    ("挖掉一个南瓜", {"type": "mine", "block": "minecraft:pumpkin"}, "minecraft:pumpkin"),
    ("挖掉一块雪", {"type": "mine", "block": "minecraft:snow_block"}, "minecraft:snow_block"),
    ("挖掉一块海绵", {"type": "mine", "block": "minecraft:sponge"}, "minecraft:sponge"),
    ("挖掉一块蜂巢", {"type": "mine", "block": "minecraft:beehive"}, "minecraft:beehive"),
    ("挖掉一块苔藓", {"type": "mine", "block": "minecraft:moss_block"}, "minecraft:moss_block"),
    ("挖掉一块幽匿", {"type": "mine", "block": "minecraft:sculk"}, "minecraft:sculk"),
    ("挖掉一块末地石", {"type": "mine", "block": "minecraft:end_stone"}, "minecraft:end_stone"),
    ("挖掉一块萤石", {"type": "mine", "block": "minecraft:glowstone"}, "minecraft:glowstone"),
    ("挖掉一块海晶灯", {"type": "mine", "block": "minecraft:sea_lantern"}, "minecraft:sea_lantern"),
    ("挖掉一块书架", {"type": "mine", "block": "minecraft:bookshelf"}, "minecraft:bookshelf"),
    ("挖掉一块工作台", {"type": "mine", "block": "minecraft:crafting_table"}, "minecraft:crafting_table"),
    ("挖掉一个熔炉", {"type": "mine", "block": "minecraft:furnace"}, "minecraft:furnace"),
    ("打掉一只僵尸", {"type": "kill", "entity": "minecraft:zombie"}, "minecraft:zombie_head"),
    ("打掉一只骷髅", {"type": "kill", "entity": "minecraft:skeleton"}, "minecraft:skeleton_skull"),
    ("打掉一只苦力怕", {"type": "kill", "entity": "minecraft:creeper"}, "minecraft:creeper_head"),
    ("打掉一只蜘蛛", {"type": "kill", "entity": "minecraft:spider"}, "minecraft:spider_eye"),
    ("打掉一只末影人", {"type": "kill", "entity": "minecraft:enderman"}, "minecraft:ender_pearl"),
    ("打掉一只溺尸", {"type": "kill", "entity": "minecraft:drowned"}, "minecraft:trident"),
    ("打掉一只尸壳", {"type": "kill", "entity": "minecraft:husk"}, "minecraft:sand"),
    ("打掉一只流浪者", {"type": "kill", "entity": "minecraft:stray"}, "minecraft:arrow"),
    ("打掉一只女巫", {"type": "kill", "entity": "minecraft:witch"}, "minecraft:brewing_stand"),
    ("打掉一只史莱姆", {"type": "kill", "entity": "minecraft:slime"}, "minecraft:slime_ball"),
    ("打掉一只岩浆怪", {"type": "kill", "entity": "minecraft:magma_cube"}, "minecraft:magma_cream"),
    ("打掉一只烈焰人", {"type": "kill", "entity": "minecraft:blaze"}, "minecraft:blaze_rod"),
    ("打掉一只恶魂", {"type": "kill", "entity": "minecraft:ghast"}, "minecraft:ghast_tear"),
    ("打掉一只凋灵骷髅", {"type": "kill", "entity": "minecraft:wither_skeleton"}, "minecraft:wither_skeleton_skull"),
    ("打掉一只猪灵", {"type": "kill", "entity": "minecraft:piglin"}, "minecraft:gold_ingot"),
    ("打掉一头疣猪兽", {"type": "kill", "entity": "minecraft:hoglin"}, "minecraft:cooked_porkchop"),
    ("打掉一只幻翼", {"type": "kill", "entity": "minecraft:phantom"}, "minecraft:phantom_membrane"),
    ("打掉一只掠夺者", {"type": "kill", "entity": "minecraft:pillager"}, "minecraft:crossbow"),
    ("打掉一只卫道士", {"type": "kill", "entity": "minecraft:vindicator"}, "minecraft:iron_axe"),
    ("打掉一只劫掠兽", {"type": "kill", "entity": "minecraft:ravager"}, "minecraft:saddle"),
    ("打掉一只守卫者", {"type": "kill", "entity": "minecraft:guardian"}, "minecraft:prismarine_shard"),
    ("打掉一只潜影贝", {"type": "kill", "entity": "minecraft:shulker"}, "minecraft:shulker_shell"),
    ("打掉一只蠹虫", {"type": "kill", "entity": "minecraft:silverfish"}, "minecraft:stone"),
    ("打掉一只末影螨", {"type": "kill", "entity": "minecraft:endermite"}, "minecraft:ender_pearl"),
    ("打掉一只烦人的蝙蝠", {"type": "kill", "entity": "minecraft:bat"}, "minecraft:bat_spawn_egg"),
    ("一口气喝下牛奶", {"type": "consume", "item": "minecraft:milk_bucket"}, "minecraft:milk_bucket"),
    ("吃掉一个苹果", {"type": "consume", "item": "minecraft:apple"}, "minecraft:apple"),
    ("吃掉一块熟牛肉", {"type": "consume", "item": "minecraft:cooked_beef"}, "minecraft:cooked_beef"),
    ("吃掉一块腐肉", {"type": "consume", "item": "minecraft:rotten_flesh"}, "minecraft:rotten_flesh"),
    ("吃掉一个金苹果", {"type": "consume", "item": "minecraft:golden_apple"}, "minecraft:golden_apple"),
    ("吃掉一块曲奇", {"type": "consume", "item": "minecraft:cookie"}, "minecraft:cookie"),
    ("吃掉一个南瓜派", {"type": "consume", "item": "minecraft:pumpkin_pie"}, "minecraft:pumpkin_pie"),
    ("喝一瓶蜂蜜", {"type": "consume", "item": "minecraft:honey_bottle"}, "minecraft:honey_bottle"),
    ("吃下一碗蘑菇煲", {"type": "consume", "item": "minecraft:mushroom_stew"}, "minecraft:mushroom_stew"),
    ("吃下一块河豚", {"type": "consume", "item": "minecraft:pufferfish"}, "minecraft:pufferfish"),
    ("吃下一颗蜘蛛眼", {"type": "consume", "item": "minecraft:spider_eye"}, "minecraft:spider_eye"),
    ("吃下烤土豆", {"type": "consume", "item": "minecraft:baked_potato"}, "minecraft:baked_potato"),
    ("啃一口甘蔗", {"type": "consume", "item": "minecraft:honey_bottle"}, "minecraft:sugar_cane"),
    ("对着工作台右键", {"type": "use_block", "block": "minecraft:crafting_table"}, "minecraft:crafting_table"),
    ("对着熔炉右键", {"type": "use_block", "block": "minecraft:furnace"}, "minecraft:furnace"),
    ("对着附魔台右键", {"type": "use_block", "block": "minecraft:enchanting_table"}, "minecraft:enchanting_table"),
    ("对着铁砧右键", {"type": "use_block", "block": "minecraft:anvil"}, "minecraft:anvil"),
    ("对着音符盒右键", {"type": "use_block", "block": "minecraft:note_block"}, "minecraft:note_block"),
    ("对着唱片机右键", {"type": "use_block", "block": "minecraft:jukebox"}, "minecraft:jukebox"),
    ("对着蛋糕右键", {"type": "use_block", "block": "minecraft:cake"}, "minecraft:cake"),
    ("对着营火右键", {"type": "use_block", "block": "minecraft:campfire"}, "minecraft:campfire"),
    ("对着灯笼右键", {"type": "use_block", "block": "minecraft:lantern"}, "minecraft:lantern"),
    ("对着蜂巢右键", {"type": "use_block", "block": "minecraft:beehive"}, "minecraft:honeycomb"),
    ("对着床右键", {"type": "use_block", "block": "minecraft:red_bed"}, "minecraft:red_bed"),
    ("对着箱子右键", {"type": "use_block", "block": "minecraft:chest"}, "minecraft:chest"),
    ("对着讲台右键", {"type": "use_block", "block": "minecraft:lectern"}, "minecraft:lectern"),
    ("对着酿造台右键", {"type": "use_block", "block": "minecraft:brewing_stand"}, "minecraft:brewing_stand"),
    ("对着重生锚右键", {"type": "use_block", "block": "minecraft:respawn_anchor"}, "minecraft:respawn_anchor"),
    ("对着钟右键", {"type": "use_block", "block": "minecraft:bell"}, "minecraft:bell"),
    ("背包里塞一把钻石镐", {"type": "have", "item": "minecraft:diamond_pickaxe", "count": 1}, "minecraft:diamond_pickaxe"),
    ("背包里攒 16 块铁锭", {"type": "have", "item": "minecraft:iron_ingot", "count": 16}, "minecraft:iron_ingot"),
    ("背包里攒 32 个圆石", {"type": "have", "item": "minecraft:cobblestone", "count": 32}, "minecraft:cobblestone"),
    ("背包里放一件鞘翅", {"type": "have", "item": "minecraft:elytra", "count": 1}, "minecraft:elytra"),
    ("背包里带一个不死图腾", {"type": "have", "item": "minecraft:totem_of_undying", "count": 1}, "minecraft:totem_of_undying"),
    ("背包里塞 64 个泥土", {"type": "have", "item": "minecraft:dirt", "count": 64}, "minecraft:dirt"),
    ("背包里带一颗末影珍珠", {"type": "have", "item": "minecraft:ender_pearl", "count": 1}, "minecraft:ender_pearl"),
    ("背包里放一把桶", {"type": "have", "item": "minecraft:bucket", "count": 1}, "minecraft:bucket"),
    ("背包里带一块下界之星", {"type": "have", "item": "minecraft:nether_star", "count": 1}, "minecraft:nether_star"),
    ("背包里塞满钻石", {"type": "have", "item": "minecraft:diamond", "count": 32}, "minecraft:diamond"),
    ("背包里带一个望远镜", {"type": "have", "item": "minecraft:spyglass", "count": 1}, "minecraft:spyglass"),
    ("背包里带一个刷子", {"type": "have", "item": "minecraft:brush", "count": 1}, "minecraft:brush"),
    ("和村民做一笔交易", {"type": "trade"}, "minecraft:emerald"),
    ("驯服一匹狼", {"type": "tame", "entity": "minecraft:wolf"}, "minecraft:bone"),
    ("驯服一只猫", {"type": "tame", "entity": "minecraft:cat"}, "minecraft:cod"),
    ("驯服一只鹦鹉", {"type": "tame", "entity": "minecraft:parrot"}, "minecraft:parrot_spawn_egg"),
    ("驯服一匹马", {"type": "tame", "entity": "minecraft:horse"}, "minecraft:saddle"),
]

PUNCH = [
    "属实把这波操作玩明白了。",
    "现场观众已经笑到在地上打滚。",
    "服务器都替你尴尬了一秒。",
    "这一手下去，全村都知道你干了什么。",
    "看起来很猛，其实就是这一下。",
    "别问，问就是熟练。",
    "做完这一步，你已经超越 90% 的玩家。",
    "这梗不用解释，懂的自然懂。",
    "有人在旁边看见了，但没人说话。",
    "伤害不大，侮辱性极强。",
    "本回合最佳操作，没有之一。",
    "拿下这一步，接下来的路好走多了。",
    "操作很朴实，效果很扎实。",
    "记住这一下，以后能吹一年。",
    "手很稳，心很慌。",
    "稳得像老手，慌得像新手。",
    "这一波，稳中带勇。",
    "事儿不大，但很有排面。",
    "全场安静了半秒。",
    "就这一下，值得截图。",
]

def make_title(meme, act_text, i):
    t = i % 6
    if t == 0:
        return f"「{meme}」{act_text}"
    if t == 1:
        return f"「{meme}」，{act_text}"
    if t == 2:
        return f"{act_text}，属实「{meme}」"
    if t == 3:
        return f"「{meme}」式{act_text}"
    if t == 4:
        return f"{act_text}？「{meme}」！"
    return f"「{meme}」一下，{act_text}"

def criteria(trig):
    t = trig["type"]
    if t == "mine":
        # 26.x 没有 mine_block 触发器，用 inventory_changed 近似“挖到并捡起该方块”
        return {"a": {"trigger": "minecraft:inventory_changed",
                      "conditions": {"items": [{"items": trig["block"]}]}}}
    if t == "kill":
        return {"a": {"trigger": "minecraft:player_killed_entity",
                      "conditions": {"entity": [{"condition": "minecraft:entity_properties",
                                                 "entity": "this",
                                                 "predicate": {"type": trig["entity"]}}]}}}
    if t == "consume":
        return {"a": {"trigger": "minecraft:consume_item", "conditions": {"item": {"items": trig["item"]}}}}
    if t == "use_block":
        return {"a": {"trigger": "minecraft:item_used_on_block",
                      "conditions": {"location": [{"condition": "minecraft:location_check",
                                                   "predicate": {"block": {"blocks": trig["block"]}}}]}}}
    if t == "have":
        return {"a": {"trigger": "minecraft:inventory_changed",
                      "conditions": {"items": [{"items": trig["item"], "count": {"min": trig["count"]}}]}}}
    if t == "trade":
        return {"a": {"trigger": "minecraft:villager_trade"}}
    if t == "tame":
        return {"a": {"trigger": "minecraft:tame_animal",
                      "conditions": {"entity": [{"condition": "minecraft:entity_properties",
                                                 "entity": "this",
                                                 "predicate": {"type": trig["entity"]}}]}}}
    raise ValueError(t)

def main():
    ROOT.mkdir(parents=True, exist_ok=True)
    adv_dir = ROOT / "data" / "hgmemes" / "advancement"
    if adv_dir.exists():
        for p in adv_dir.glob("*.json"):
            p.unlink()
    adv_dir.mkdir(parents=True, exist_ok=True)
    (ROOT / "pack.mcmeta").write_text(json.dumps({"pack": {"description": "梗成就 1000 条", "min_format": 82, "max_format": 125}}, ensure_ascii=False), encoding="utf-8")

    seen_title = set()
    seen_pair = set()
    made = 0
    i = 0
    while made < 1000:
        meme = MEMES[i % len(MEMES)]
        act = ACTIONS[(i * 7 + i // len(MEMES)) % len(ACTIONS)]
        act_text, trig, icon = act
        title = make_title(meme, act_text, i)
        key = (meme, act_text)
        if title in seen_title or key in seen_pair:
            i += 1
            continue
        seen_title.add(title)
        seen_pair.add(key)
        desc = PUNCH[(i * 13) % len(PUNCH)]
        data = {
            "display": {
                "icon": {"id": icon},
                "title": {"text": title, "color": "light_purple"},
                "description": {"text": desc, "color": "gray"},
                "frame": "task",
                "show_toast": True,
                "announce_to_chat": False,
                "hidden": False,
            },
            "criteria": criteria(trig),
            "requirements": [["a"]],
        }
        name = f"m{made + 1:04d}.json"
        (adv_dir / name).write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        made += 1
        i += 1
        if i > 200000:
            break
    print("files", made, "unique titles", len(seen_title))
    trig_count = collections.Counter()
    for p in adv_dir.glob("*.json"):
        d = json.loads(p.read_text(encoding="utf-8"))
        for c in d["criteria"].values():
            trig_count[c["trigger"].split(":")[1]] += 1
    print(trig_count)
    # 打包
    out = pathlib.Path(r"./mods-src\hgdz_memes.zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(ROOT.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(ROOT).as_posix())
    print("zip", out.stat().st_size, "entries", len(zipfile.ZipFile(out).namelist()))

if __name__ == "__main__":
    main()
