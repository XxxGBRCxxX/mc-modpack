XPlus 26.1.2 服务端加装包（免客户端版）
=========================================
原则：客户端不装这些 mod，玩家照样能进服、能正常玩。
     所有需要客户端同步装 mod 的内容（假人/NPC、墓碑、睡袋、搬箱子、
     坐下、语音、GUI 商店、货币物品）已全部移除，不予保留。

一、怎么装
1) 解压后把 mods/ 里的 11 个 jar 拷进服务端 mods/（与主包 40 个并存）
2) 把 config/ 里的 7 项拷进服务端 config/（已有的直接覆盖）
3) 重启服务器

二、这 11 个是什么
  chunky               预先生成区块
  bluemap              网页地图（TCP 8100）
  cantixray            反 X-Ray（与 zfastnoise 二选一）
  ledger               方块/物品流水（/lg search、/lg rollback）
  servercore           服务端优化与实用命令
  spark                性能诊断（/spark tps）
  fastback             快照备份（/backup）
  mob-heads + lib_5555ff  生物头颅掉落（纯数据，无新注册表）
  trade-cycling        村民交易刷新
  open-parties-and-claims   领地与组队保护（见下方说明）

三、关于 open-parties-and-claims
  保护判定完全在服务端；客户端不装也能被保护，只是看不到区块地图叠加。
  命令：/claim 圈地、/party 组队、（OP）/opac 管理。
  如果极少数情况下玩家进服被踢，先删掉这一个 jar 再试——它不影响其它功能。

四、已删除、需要客户端同步的（不再提供）
  easy_npc（NPC 三件套）、universal-graves（墓碑）、comforts（睡袋）、
  carry-on（搬箱子）、sit!+otterlib（坐下）、simple-voice-chat（语音）、
  gui-shop（图形商店）、saros-money（货币物品）、polymer-bundled（墓碑用前置）
  原因：它们会往注册表里加东西，客户端没有就报
        “xxx 注册表不存在于客户端中”并直接断线。

五、判据
  启动日志出现 Loading N mods（比主包多 11）且 Done，无 Incompatible。
