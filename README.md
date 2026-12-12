# XPlus 26.1.2 服务端整合包

> MC 26.1.2 服务端整合与成就汉化

![platform](https://img.shields.io/badge/platform-Windows-0ea5e9) ![platform](https://img.shields.io/badge/platform-Linux-64748b) ![stack](https://img.shields.io/badge/stack-Python-94a3b8) ![stack](https://img.shields.io/badge/stack-Java-94a3b8) ![stack](https://img.shields.io/badge/stack-mcfunction-94a3b8)

## 简介

围绕 Minecraft 26.1.2 与 Fabric 0.19.3 攒出来的一套服务端构建流程：脚本从 Modrinth 递归补齐模组、按清单拉 Java 25 与客户端；自写模组负责假人与十六个榜的侧边栏，数据包把网络梗做成一千多条成就，两个成就包整包汉化，最后打成可直接上传开服的服务端包与说明文档。

**要点**

- 侧边栏 16 个榜全读原版统计，客户端不装模组也一样
- 汉化写进数据包，换包前删旧包避免进度重复定义
- 假人一出生就进「假人」队，四个榜每秒被清零
- 配置全部预生成，BlueMap 上传即可渲染网页地图
- 挖呀挖=挖沙子、摸鱼=钓鱼，梗与动作逐条对上号

## 功能（共 21 项）

### 构建流水线（5）

- **模组依赖递归抓取** — getmods.py 按 26.1.2 与 fabric 过滤 Modrinth，release 优先，再顺 required 依赖往下走三层补齐前置，缺版本会指名是哪个模组。
- **Java 25 按清单拉取** — getjre.py 读 piston-meta 的 manifest，逐条下载后先写 .tmp 再原子改名，已存在且校验通过就跳过，断点重跑不重复下载。
- **客户端一键装机** — install_client.py 把 26.1.2、Fabric 0.19.3 与整合包装进 PCL 目录，线程池并发拉库与资源，按 sha1 校验、失败重试四次。
- **模组检索小工具** — msearch、mver、dsearch、check2、check26、getextra 一组脚本：按 facets 搜 26.1.2 fabric、批量查版本、探测候选模组。
- **汉化词表抽取** — translate_adv.py 从数据包的 advancement 里抽标题与描述，把 translate、text、extra 三种写法展平去重，攒成待译词表再回写。

### 数据包与计分板（3）

- **成就 id 全量扫描** — gen_board.py 从服务端 jar 与两个成就包里扫出全部 advancement id，按命名空间记下来，成就数就照这份清单点，一条只算一次。
- **十六个榜轮播** — 服务端算十六个榜：挖掘、合成、拾取、丢弃都是逐项相加，成就按命名空间分账；侧边栏轮换显示，客户端不装模组也能看。
- **一千多条梗成就** — gen_memes.py 把梗与具体动作配对，生成七个分类页签、每条都无前置，图标跟着动作走；成品里一千零三十一个文件含页签根节点。

### 汉化（3）

- **BACAP 整包汉化** — 1288 个成就文件改写 1218 个、替换 2436 条标题与描述，译文取官方语言包的 3460 条，只剩 12 条留英文并写明原因。
- **Advancements+ 汉化** — 576 个成就里 921 条英文标题与描述逐条译成简体再重打包；这个包官方没有中文语言包，客户端也不用再装别的东西。
- **资源包补语言文件** — hgdz_zh_patch 给只有英文 lang 的模组补 zh_cn.json 打进资源包，服务端侧就显示中文，不指望客户端装什么。

### 玩家侧（3）

- **cbot 假人模组** — 自写 Fabric 模组：每人最多五个、只能动自己的，出生后两秒内传送到脚下、最多重试六次，统一打上假人标签。
- **假人不进榜** — 名字以 bot 开头或被收进假人队的一律跳过，四个榜每分钟清一次旧分数，侧边栏与成就数里都不会出现它们。
- **坐下与站起** — cbot 里顺带注册了坐下与站起，还提供一次补满假人上限的子命令；玩家权限只走 carpet 的 commandPlayer ops。

### 分发与部署（4）

- **开箱即用服务端包** — dist_v23 里 56 个 jar、预生成 config、五个数据包与说明文档一并打齐，压成 zip 直接上传就能开服。
- **BlueMap 预配置** — config/bluemap 里 accept-download 已勾上，存储、端口与三个维度的地图配置全部预生成，开服即可渲染网页地图。
- **RankBoard 预配置** — 第三方排行榜模组的配置也预生成：十九个榜的中文名与颜色、二十秒轮播、网页监听 8765，玩家进服弹菜单。
- **假人开关数据包** — hgdz_botcfg 在每次开服把无限玩家上限与 commandPlayer ops 设回去，换存档或换机后假人系统不会整个失效。

### 说明文档（3）

- **上传与验证清单** — 上传说明写了包内清单、Java 25 与端口要求、五步上传，以及控制台里五条验证命令，装完自己就能核对是否生效。
- **三份使用说明** — 假人、排行榜与梗成就各一份说明：命令怎么敲、十六个榜各算什么、一千多条梗成就怎么查，都按玩家视角写。
- **汉化说明** — 汉化说明逐条交代两个成就包改了多少文件、多少条，并提醒换包前先删旧包，否则进度会重复定义。

## 技术栈

`Python` `Java` `mcfunction`

## 快速开始

**这是什么**

Minecraft 26.1.2 服务端整合包的**构建脚本集**：拉模组、拉 JRE、生成成就板、汉化词表、打包成 mrpack 与一键包。

**顺序**

```
python getmods.py        # 拉模组到 mods-src/
python getjre.py         # 拉 JRE
python translate_adv.py  # 生成汉化词表
python gen_board.py      # 生成成就展示板
```

**产物**

成品整合包与客户端安装器体积过大未入库（`install_client.py` 会装到本机 PCL 目录），脚本与词表全在仓库里。

**说明**

所有可调路径都在脚本顶部的常量里，默认落在 `./mods-src`（首次运行 `getmods.py` 时自动创建），改一处即可。

## 参考项目

本项目在设计与实现过程中参考了以下开源项目与技术资料：

- [Modrinth API v2](https://api.modrinth.com/v2/) — 模组检索、版本与依赖解析
- [Mojang piston-meta](https://piston-meta.mojang.com/) — Java 25 版本清单
- [MyMemory 翻译接口](https://api.mymemory.translated.net/get) — 批量汉化，实测会撞 429
- [CFPAOrg/Minecraft-Mod-Language-Package](https://github.com/CFPAOrg/Minecraft-Mod-Language-Package) — 模组汉化资源包（整合包内置汉化的来源）
- [gnembon/ca](https://github.com/gnembon/ca) — Carpet Addition（服务端技术向模组）
- [liuyuexiaoyu1/Carpet-Igny-Addition](https://github.com/liuyuexiaoyu1/Carpet-Igny-Addition) — Carpet 扩展模组
- [tiehu/carpet-bot-limit](https://github.com/tiehu/carpet-bot-limit) — 假人数量限制模组
- [Nettakrim/Fake-AFK](https://github.com/Nettakrim/Fake-AFK) — 伪 AFK 模组
- [Craemon/Players-Drop-Heads](https://github.com/Craemon/Players-Drop-Heads) — 玩家掉落头颅模组
- [halfkite/rankboard](https://github.com/halfkite/rankboard) — 在线时长排行榜模组
- [Cjsah/ModWrapper](https://github.com/Cjsah/ModWrapper) — 模组包装/兼容层
- [adoptium/temurin25-binaries](https://github.com/adoptium/temurin25-binaries) — Java 25 运行时（服务端启动环境）

感谢原作者的公开工作。

## 引用的资源与接口

- [Modrinth 搜索端点（facets 限 26.1.2 与 fabric）](https://api.modrinth.com/v2/search)
- [Minecraft 资源与库下载（按 sha1 校验）](https://resources.download.minecraft.net/)

## 关于 Vibe Coding

是边玩边攒出来的：模组一个个试、汉化一批批机翻再校，遇到「进度重复定义」「注册表被踢」这类坑就写进说明文件，脚本全是一次性用途但都有注释。

> 本项目的开发方式属于 Vibe Coding：由人确定方向、结构与验收标准，AI 承担大量具体编码与排查，人负责逐项核对、跑通、改口径。代码按"能跑通、说得清"的标准交付，不假装是流水线工程。

## 现状与已知不足

v23 已出可上传的服务端 zip（56 个 jar、BlueMap 配置、两个中文成就包与梗成就）；汉化为机翻加校订，仍有少量条目留英文；梗成就未逐条回归。

## 交流

QQ 群：**1131347924**

<img src="assets/qq-group.png" width="240" alt="QQ 群二维码">

## 声明

- 本项目为个人学习与自用工具，代码仅供交流参考，请自行评估在你所在环境中的合规性。
- 仓库内不含任何真实账号、密钥、题库或他人隐私数据；示例配置中的凭据均为占位符。
- 与项目无关的第三方平台、商标、接口归各自所有者。


<!-- kit:limits:begin -->

## 已知限制

- 只针对 26.1.2 这一个版本，其它版本不保证能用。
- 需要 Java 21+（服务端按 25 配的），不含游戏本体与正版账号。
- 成就汉化是覆盖式资源包，与原版成就名冲突时以本包为准。

<!-- kit:limits:end -->

<!-- kit:footer -->

---

## 许可证

本仓库以 **MIT** 许可发布，见 [LICENSE](LICENSE)。转载、二次开发请保留版权声明。

## 反馈

- 问题与建议：本仓库 Issues
- 交流群：QQ 群 **1131347924**（[一键加群](https://qm.qq.com/q/6AIIn87Luo)）