# 硬件性能对照表 · Hardware Benchmark Compare

把**台式机显卡**和**笔记本显卡**、**台式 CPU** 和**移动 CPU**放在同一条跑分标尺上对比的小工具：桌面版（Windows / Python · Tkinter）和手机版（Android / Flutter）双端，数据同源。

> 解决的问题：想知道「我这台 1060 6G 的台式机，比朋友的 4060 笔记本快多少？」「R7-6800H 和 i7-12700H 差几成？」——一般参数表只给你规格，不给你统一口径的性能。这个工具直接把 3DMark Time Spy 显卡分、PassMark CPU Mark 多核分（旁边另附 PassMark 单线程分）并到一张表里，按倍数关系看差距。

![桌面版 v2.2 显卡分区](screenshots/desktop_v22_gpu.png)

处理器分区：PassMark CPU Mark 口径，和网上跑分同一把尺子；右边「单核」列是 PassMark 单线程分，31 款常用至强混在总榜里：

![桌面版 v2.2 处理器分区](screenshots/desktop_v22_cpu.png)

AI 算力卡分区（BF16 密集算力 / 显存 / 带宽）：

![AI 算力卡](screenshots/desktop_v22_ai.png)

「数据来源」分区：每个站点拿了什么、口径差在哪、点名字直接打开——都在程序里：

![数据来源](screenshots/desktop_v22_src.png)

## 功能

- **四个分区**：显卡 GPU（120 款，含核显、老卡、中国特供）｜处理器 CPU（125 款，消费级 + 31 款常用至强 + 43 条早年平台）｜AI 算力卡（24 款，按 BF16 + 显存 + 带宽比较）｜数据来源（9 个站点的链接与口径说明）
- **同尺混排**：台式和笔记本不分页，同一个榜单里按跑分排序
- **跑分口径**：显卡 = 3DMark Time Spy 显卡分（Graphics Score），CPU = **PassMark CPU Mark 多核** + **PassMark 单线程分（单核列）**（多核取自天梯排行榜 rank.6idc.com，单核取自 PassMark 官方 singleThread 榜，两把尺都是 PassMark）；AI 卡不看 3DMark，用 BF16 密集算力 + 显存 + 带宽
- **档位标签**：集显 / 入门 / 中低 / 中端 / 中高 / 高端 / 旗舰，按跑分区间自动标注（CPU 阈值 5000 / 12000 / 22000 / 33000 / 48000，v2.2 按 PassMark 分布重定）
- **可信度标签**：每行标注 A 多源实测（±5%）/ B 公开平均（±10–15%）/ C 模型估算（±20–30%），可按可信度筛选
- **标签徽标**：`常用至强` `中国特供` `老卡` `老卡·折算` `魔改` `早年` `核显`，一眼看出这条记录的性质
- **备注**：有 `⋯` 的行鼠标悬停可看该型号的补充说明（阉割点、折算方式、跨源排序冲突等）
- **筛选与搜索**：平台（台式 / 笔记本）、厂商（NVIDIA / AMD / Intel / 华为，带品牌色点）、可信度（A / B / C）、型号或标签关键词
- **排序**：性能高→低、低→高、年份新→旧
- **倍数对比**：点最多 4 行，以第一行为基准显示 `2.35×` 这类倍数
- **零依赖**：桌面版只用 Python 标准库 tkinter；手机版只依赖 Flutter SDK 本身

收录规模：**120 款显卡** + **125 款 CPU**（其中 31 款常用至强）+ **24 款 AI 算力卡** + **8 个数据来源**。

## 分区与标签怎么分

| 分区 | 包含什么 | 标签规则 |
| --- | --- | --- |
| 显卡 GPU | 全部 120 条，含 GTX 500 系以来老卡、核显、5090D 等特供卡、3080 20G 魔改 | `老卡`（DX11 时代，Time Spy 可测但偏低）｜`老卡·折算`（Fermi / HD 6000 系无 DX12，按规格折算，不能与实测混比）｜`中国特供`｜`魔改`｜`核显` |
| 处理器 CPU | 全部 125 条：消费级 + 31 款常用至强 + 43 条早年平台 | `常用至强`（二手市场常见，与消费级同台比较）｜`早年`（2018 年及更早的平台） |
| AI 算力卡 | 24 条，字段与其他分区不同：类别 / BF16 算力 / 显存 / 带宽 | 类别：`数据中心`｜`工作站`｜`特供`｜`消费卡` |
| 数据来源 | 9 条，写明每个站拿了什么数据、口径差在哪 | —— |

**为什么老至强总分看着不低**（v2.2 加「单核」列的起因）：PassMark 的总分是**多核吞吐**，12 核的老至强能和 8 核的新移动 U 打平，但单核差一半，游戏和日常响应完全不是一回事。三行实测（同一批数据、两家站点互差 ≤2%）：

| 型号 | 总分 | 单核 | 说明 |
| --- | --- | --- | --- |
| 至强 E5-2680 v3（2014，12 核 DDR3） | 14,909 | 1,794 | 6idc 14,909｜PassMark 官方 14,731 |
| 锐龙 7 1700（2017，8 核） | 14,798 | 1,996 | 6idc 14,798｜PassMark 官方 14,718 |
| i7-10875H（2020，笔记本 8 核） | 14,618 | 2,677 | 6idc 14,618｜PassMark 官方 14,332 |

总分三家几乎一样，单核 i7-10875H 是 E5-2680 v3 的 1.5 倍——所以看游戏、看桌面响应，以「单核」列为准；看渲染、压缩、虚拟机这类能跑满全部核心的活，才看总分。

**至强为什么只留 31 款**：v2.0 曾把 224 款至强全量收进独立分区，但可扩展至强（Bronze/Silver/Gold/Platinum）、W-3300、W5/W7/W9 这些企业型号对个人装机基本无意义，反而把处理器总榜刷成服务器型号列表。v2.1 直接删掉冷门 193 条，只保留 E3-12xx v2–v6、E5-26xx v2–v4、至强 E-21xx/22xx、W-21xx 这类二手市场真正在用的型号。

## 目录结构

```
├── data/hardware.json        # 唯一数据源：跑分表 + AI 算力表 + 来源 + 口径说明 + 档位阈值
├── desktop/
│   ├── hardware_compare.py   # 桌面版（Windows，Tkinter 单文件）
│   └── build_exe.ps1         # PyInstaller 打包成单文件 exe
├── android/                  # 手机版（Flutter 工程，lib/main.dart 为全部界面代码）
├── tools/
│   ├── sync_data.py          # 把 JSON 回写进两个前端的内联数据表（含来源表）
│   └── check_data.py         # 数据完整性检查（CI 用）
├── screenshots/
└── docs/data.md              # 跑分口径、数据来源与已知偏差
```

## 快速开始

### 桌面版（Windows）

```powershell
python desktop/hardware_compare.py
```

打包为单文件 exe（需要 `pip install pyinstaller`）：

```powershell
powershell -ExecutionPolicy Bypass -File desktop/build_exe.ps1
# 产物：dist/hardware_compare.exe
```

也支持在 macOS / Linux 上直接运行（字体与 DPI 适配主要针对 Windows 调优）。

### 手机版（Android）

```bash
cd android
flutter pub get
flutter build apk --release
# 产物：build/app/outputs/flutter-apk/app-release.apk
```

需要 Flutter 3.35+ / Dart 3.9+（当前开发环境 Flutter 3.50.4 / Dart 3.14.4），minSdk 24。

## 数据怎么来的

`data/hardware.json` 是唯一真源，两个前端的内联表由脚本生成，**改数据只改 JSON**：

```bash
python3 tools/sync_data.py           # 回写 desktop/*.py 和 android/lib/main.dart
python3 tools/sync_data.py --check   # 校验两边是否与 JSON 一致（CI 会跑）
python3 tools/check_data.py          # 完整性、标签、备注长度等检查
```

### 三套口径

| 类别 | 基准 | 数据来源 | 说明 |
| --- | --- | --- | --- |
| 显卡 | 3DMark Time Spy · Graphics Score | 3DMark 结果库 + 公开评测 | 只取显卡分，避开 CPU 强弱干扰 |
| CPU | **PassMark CPU Mark（多核）+ Thread Rating（单核）** | 多核取天梯排行榜 rank.6idc.com、单核取 PassMark 官方 singleThread 榜，两源交叉核对 | 全网最通行的 CPU 综合分，老平台与至强也都有数；单核分补上「总分虚高」的短板 |
| AI 算力卡 | BF16 / FP16 张量密集算力 | NVIDIA / AMD / 华为官方规格 | 另列显存与带宽，因为大模型能不能跑主要看这两项 |

**为什么 CPU 从 Cinebench R23 换成 PassMark**：v2.0 的 CPU 分是 R23 口径，但至强那批又混了 PassMark 量级，导致 `i5-12400F` 与 `E5-2699 v4` 的关系和网上任何站点都对不上，看起来「离谱」。v2.1 全部统一到 PassMark CPU Mark：直接取天梯排行榜的公开值（抽检与 PassMark 官方逐款相差 0.3% 左右，等于同一把尺），两源差异超过 8% 的行在备注里写出官方值。v2.2 再把 PassMark 单线程分并进同一行（「单核」列），因为只给多核总分，2014 年的 12 核至强会显得和 2020 年的 8 核移动 U 一样强，容易被误读。

每行带一个**可信度**字段（当前分布：显卡 A56 / B55 / C9，CPU B124 / C1）：

| 标记 | 含义 | 典型范围 | 误差 |
| --- | --- | --- | --- |
| **A** | 多份独立评测互证 | RTX 30/40/50、RX 6000–9000、Arc、H100 / A100 等主力卡 | ±5% |
| **B** | 公开基准的平均分 | 本表全部 CPU（PassMark 口径）、移动显卡、核显、老卡、特供卡 | ±10–15% |
| **C** | 无公开数据，按相邻档位换算 | PassMark 未收录的个别型号、5090D V2、昇腾 910B、魔改卡 | ±20–30% |

除此之外还有：

- 受功耗墙、散热、驱动影响，实际有 **±10%** 浮动，笔记本更明显（同型号 130W 和 60W 能差两成）
- 核显跑分随内存频率与功耗设定浮动更大
- 同一型号的台式/笔记本版本被拆成两条独立记录（如 `RTX 4060` 与 `RTX 4060 笔记本 140W`）
- **至强按单路 1P 取值**：双路整机约为表内分数的 1.7–1.9 倍，不单独列行
- **特供卡单列**：`RTX 5090D`（2025-01，AI TOPS 2375 ≈ 原版 3352 的 71%）、`RTX 5090D V2`（2025-08，显存降到 24G / 384bit / 1344GB/s）、`RTX 4090D`（CUDA 14592 vs 16384）、`H20`（BF16 148 TFLOPS，约 H100 SXM 的 15%）、`A800 / H800`（算力同原版，NVLink 砍到 400GB/s）——备注里都写明了阉割点
- **显卡不用 PassMark G3D**：G3D（天梯排行榜显卡榜）顶级卡会挤成一团（它记 5090D 42,306 > 5090 39,521）、老卡偏宽松，只用来核对排序；与本表 Time Spy 排序冲突的 4 对型号已在备注标注

详见 [docs/data.md](docs/data.md)。如果手上有更准的实测数据，欢迎提 PR 直接改 JSON——只要能贴出来源，比现在的近似值更可信就合并。

## 为什么不做成网页 / App Store 应用

- 桌面版坚持**双击即开**，不联网、不装运行时、不写注册表
- 手机版坚持**离线**，跑分表打进 APK，不请求任何接口

## 与同类项目的区别

市面上有 TechPowerUp GPU Database、PassMark、hwbench 这类**数据库网站**，也有 Phoronix Test Suite、LocalScore 这类**实测基准工具**；本项目两者都不是：它是一张**可离线、可筛选、可算倍数的对比表**，数据来自这些公开站点并注明出处，只读不测，桌面和手机双端、数据以 JSON 开源、没有服务端。

## English

A tiny offline hardware comparison tool: desktop GPUs vs laptop GPUs, desktop CPUs vs mobile CPUs on one scoring scale (3DMark Time Spy Graphics / PassMark CPU Mark), plus an AI-accelerator table (BF16 dense TFLOPS / VRAM / bandwidth) and an in-app "Data sources" page listing every site used and how its scale differs. China-market cut-down cards (RTX 5090D, 5090D V2, 4090D, H20, A800, H800) are flagged with their reduced specs. Two frontends (Windows Tkinter, Android Flutter) sharing one dataset in `data/hardware.json`. Scores are rounded approximations of published averages (±10% in practice). MIT licensed, contributions welcome.

## 许可

[MIT](LICENSE)。跑分数据本身属于公开事实性数据，欢迎在保留出处的前提下自由使用。
