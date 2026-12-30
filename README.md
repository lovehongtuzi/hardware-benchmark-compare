# 硬件性能对照表 · Hardware Benchmark Compare

把**台式机显卡**和**笔记本显卡**、**台式 CPU** 和**移动 CPU**放在同一条跑分标尺上对比的小工具：桌面版（Windows / Python · Tkinter）和手机版（Android / Flutter）双端，数据同源。

> 解决的问题：想知道「我这台 1060 6G 的台式机，比朋友的 4060 笔记本快多少？」「R7-6800H 和 i7-12700H 差几成？」——一般参数表只给你规格，不给你统一口径的性能。这个工具直接把 3DMark Time Spy 显卡分、Cinebench R23 多核分并到一张表里，按倍数关系看差距。

![桌面版 v1.5 GPU 页](screenshots/desktop_v15_gpu.png)

只筛「C 估算」时的至强视图（一眼看清哪些数字只能用于量级判断）：

![只显示 C 级](screenshots/desktop_v15_confC.png)

## 功能

- **同尺混排**：台式和笔记本不分页，同一个榜单里按跑分排序
- **跑分口径**：显卡 = 3DMark Time Spy 显卡分（Graphics Score），CPU = Cinebench R23 多核分
- **档位标签**：集显 / 入门 / 中低 / 中端 / 中高 / 高端 / 旗舰，按跑分区间自动标注
- **可信度标签**：每行标注 A 多源实测（±5%）/ B 公开平均（±10–15%）/ C 模型估算（±20–30%），可按可信度筛选
- **筛选与搜索**：平台（台式 / 笔记本）、厂商（NVIDIA / AMD / Intel，带品牌色点）、可信度（A / B / C）、型号关键词
- **排序**：性能高→低、低→高、年份新→旧
- **倍数对比**：点最多 4 行，以第一行为基准显示 `2.35×` 这类倍数（桌面版点两行即可；手机版同等交互）
- **零依赖**：桌面版只用 Python 标准库 tkinter；手机版只依赖 Flutter SDK 本身

当前收录 **92 款显卡**（核显 → RTX 5090 / RX 9070 XT / Arc B580）、**282 款 CPU**（i5-7200U → R9-9950X3D / 酷睿 Ultra 9 285K，含 224 款 Intel 至强 Xeon）。

## 目录结构

```
├── data/hardware.json        # 唯一数据源：跑分表 + 口径说明 + 档位阈值
├── desktop/
│   ├── hardware_compare.py   # 桌面版（Windows，Tkinter 单文件）
│   └── build_exe.ps1         # PyInstaller 打包成单文件 exe
├── android/                  # 手机版（Flutter 工程，lib/main.dart 为全部界面代码）
├── tools/
│   ├── sync_data.py          # 把 JSON 回写进两个前端的内联数据表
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
```

跑分取**公开平均分近似值**（媒体评测与社区跑分的中位水平，取整到 50–500），不是某一台机器的实测值。

每行带一个**可信度**字段，告诉你这个数字有多硬（当前分布：显卡 A49 / B42 / C1，CPU A26 / B165 / C91）：

| 标记 | 含义 | 典型范围 | 误差 |
| --- | --- | --- | --- |
| **A** | 多份独立评测互证 | 桌面酷睿 8–14 代、锐龙 5000–9000、RTX 30/40/50、RX 6000–9000、Arc | ±5% |
| **B** | 公开平均，样本分散 | 移动 CPU 与移动显卡、核显、老卡、E3 / E5 / 至强 E / W-2100–3300 | ±10–15% |
| **C** | 按核心数×频率外推 | 可扩展至强（Bronze/Silver/Gold/Platinum）、W-3300、W5/W7/W9、魔改卡 | ±20–30% |

拿表做二手服务器/工作站决策时，只信 A/B；C 只用来判断量级，别当精确值。除此之外还有：

- 受功耗墙、散热、驱动影响，实际有 **±10%** 浮动，笔记本更明显（同型号 130W 和 60W 能差两成）
- 核显跑分随内存频率与功耗设定浮动更大
- 同一型号的台式/笔记本版本被拆成两条独立记录（如 `RTX 4060` 与 `RTX 4060 笔记本 140W`）
- **E5 v3 已做单调性校正**：E5-2650/2660/2670/2680 v3 原来略高于同型号 v4（Broadwell 应不低于 Haswell），已按核数×频率下调至 7,600 / 8,100 / 9,000 / 9,700
- **至强（Xeon）按单路 1P 取值**：E3 / E5 / 可扩展 Bronze·Silver·Gold·Platinum / 至强 E / 至强 W 全系共 224 条，双路整机约为表内分数的 1.7–1.9 倍，不单独列行；搜索框输入「至强」即可筛出

详见 [docs/data.md](docs/data.md)。如果你手上有更准的实测数据，欢迎提 PR 直接改 JSON——只要能贴出来源，比现在的近似值更可信就合并。

## 为什么不做成网页 / App Store 应用

- 桌面版坚持**双击即开**，不联网、不装运行时、不写注册表
- 手机版坚持**离线**，跑分表打进 APK，不请求任何接口，因此只有 45MB（Flutter 引擎占大头）

## 与同类项目的区别

市面上有 TechPowerUp GPU Database、PassMark、hwbench 这类**数据库网站**，也有 Phoronix Test Suite、LocalScore 这类**实测基准工具**；本项目两者都不是：它是一张**可离线、可筛选、可算倍数的对比表**，只读不测，桌面和手机双端、数据以 JSON 开源、没有服务端。

## English

A tiny offline hardware comparison tool: desktop GPUs vs laptop GPUs and desktop CPUs vs mobile CPUs on one scoring scale (3DMark Time Spy Graphics / Cinebench R23 Multi), with filtering, sorting and ratio comparison. Two frontends (Windows Tkinter, Android Flutter) sharing one dataset in `data/hardware.json`. Scores are rounded approximations of published averages (±10% in practice). MIT licensed, contributions welcome.

## 许可

[MIT](LICENSE)。跑分数据本身属于公开事实性数据，欢迎在保留出处的前提下自由使用。
