# 硬件性能对照表 · Hardware Benchmark Compare

[![Release](https://img.shields.io/github/v/release/lovehongtuzi/hardware-benchmark-compare)](https://github.com/lovehongtuzi/hardware-benchmark-compare/releases) [![License](https://img.shields.io/github/license/lovehongtuzi/hardware-benchmark-compare)](LICENSE) [![更新记录](https://img.shields.io/badge/%E6%9B%B4%E6%96%B0%E8%AE%B0%E5%BD%95-CHANGELOG-blue)](CHANGELOG.md)

## 下载

| 要什么 | 直接点这里 |
| --- | --- |
| Windows 桌面版（单文件，双击即开） | [Hardware-Benchmark-Compare-v3.9.3-win64.exe](https://github.com/lovehongtuzi/hardware-benchmark-compare/releases/download/v3.9.3/Hardware-Benchmark-Compare-v3.9.3-win64.exe) |
| Android 安装包 | [Hardware-Benchmark-Compare-v3.9.3.apk](https://github.com/lovehongtuzi/hardware-benchmark-compare/releases/download/v3.9.3/Hardware-Benchmark-Compare-v3.9.3.apk) |
| 两个都要（一个 ZIP） | [Hardware-Benchmark-Compare-v3.9.3-bundle.zip](https://github.com/lovehongtuzi/hardware-benchmark-compare/releases/download/v3.9.3/Hardware-Benchmark-Compare-v3.9.3-bundle.zip) |
| 只要源码 | 页面上方绿色 `代码` 按钮 → `下载 ZIP` |

也可以在页面右侧 `Releases / 发行` 里点开 `v3.9.3`，底部 `Assets / 资产` 就是上面这几个文件（GitHub 会把中文文件名整段吞掉，所以资产名用英文，下载后重命名成中文不影响运行）。

把**台式机显卡**和**笔记本显卡**、**台式 CPU** 和**移动 CPU**放在同一条跑分标尺上对比的小工具：桌面版（Windows / Python · Tkinter）和手机版（Android / Flutter）双端，数据同源。

> 解决的问题：想知道「我这台 1060 6G 的台式机，比朋友的 4060 笔记本快多少？」「R7-6800H 和 i7-12700H 差几成？」——一般参数表只给你规格，不给你统一口径的性能。这个工具把 3DMark 显卡分（附带显存 / 带宽 / 功耗）和 PassMark CPU 单核、多核（附带核心数 / 功耗）并到一张表里，按倍数关系看差距。

![桌面版 v3.7 显卡分区](screenshots/desktop_v37_gpu.png)

CPU 拆成两张榜，一张按单核成绩排、一张按多核成绩排，两张榜都同时给出单核、多核、核心数、功耗：

![CPU 单核榜](screenshots/desktop_v37_cpu_st.png)

![CPU 多核榜](screenshots/desktop_v37_cpu_mt.png)

AI 算力卡分区（BF16 密集算力 / 显存 / 带宽）：

![AI 算力卡](screenshots/desktop_v37_ai.png)

「数据来源」分区：每个站点拿了什么、口径差在哪、点名字直接打开——都在程序里：

![数据来源](screenshots/desktop_v37_src.png)

## v3.9.3 改了什么（2027-01-02）

**全面复查「规格误标 / 该录未录 / 搜索搜不到 / 源站异常分」：显卡 517 → 534 款。**

- **补录 17 款常见型号**：RX 570 / RX 470 / HD 7950 / R9 Nano / Arc A350 / Xe DG1 / RX 560 XT，以及 RX 580 Mobile、GTX 1080 笔记本、RTX 2080 SUPER / 2070 SUPER 笔记本、Arc A550M / A350M、RTX 3080 16G 笔记本和 3 款 MX450（按 TGP / 显存类型分 SKU）；分数全部取自同一张 TopCPU 627 榜快照。
- **纠正 14 项规格**：如 GTX 1080 / 1080 Ti / Vega 64 / Vega 56 / R9 390 / GTX 1650（桌面 + 移动）/ RTX 3060 笔记本 / RTX 4060 / GT 1030 / RTX 3050 笔记本的带宽，HD 7750 / GT 640 容量，以及 GT 940MX 榜单分对应的 DDR3 2G 规格归位；跑分不变。
- **隔离 7 张源站串分老卡**（HD 4350 / HD 5570 / 9500 GT / HD 6850 / HD 5670 / HD 7650M / GT 330M）：分数明显违背硬件定位且不支持 DX12，转「待定」不计分，行保留。
- **搜索更好用**：可直接搜显卡分数（如 `48052`）、中文品牌（`英伟达` / `英特尔` / `超威`）、档位（`旗舰`）、带单位的带宽位宽（`256gb/s` / `256bit`）和中文功耗（`185瓦`）；CPU 支持搜「锐龙 / 酷睿」。
- 详见 [CHANGELOG.md](CHANGELOG.md) 与 [docs/data.md](docs/data.md)。

## v3.9 改了什么

**显卡型号从 119 款补到 517 款（新增 398 款），覆盖桌面 / 笔记本 / 核显 / 专业卡 / 矿卡魔改；旧 119 行的跑分与规格一个数都没改。**

- **同榜同口径扩充**：新增 398 款的 3DMark Time Spy **显卡分（Graphics Score）**全部取自 TopCPU 同一张 627 款排行榜的 2026-12-31 快照（分数集合逐款核对，无一条估算 / 折算 / 统一系数）；显存 / 位宽 / 带宽 / 功耗 / 年份以 6idc 显卡榜 2027-01-01 快照的 370 个详情页为主，缺失或串页的用 NVIDIA / AMD / Intel 官方规格补正。
- **补齐以前搜不到的卡**：NVIDIA RTX 50 / 40 / 30 / 20 / 10 系桌面与笔记本、AMD RX 9000 / 7000 / 6000 / 5000 系与 Radeon 核显、Intel Arc 独显与酷睿核显；另收 **103 张专业卡**（RTX PRO / Quadro / Tesla / Radeon Pro / FirePro，新增墨青色「专业卡」标签）、61 款核显、P104 / P106 三张矿卡魔改。笔记本移动卡与嵌入式模块统一归「笔记本」平台，名称保留「嵌入式」。
- **规格纠错与留痕**：Quadro P5000 / P4000 带宽按 NVIDIA 官方 datasheet 更正为 288 / 243 GB/s；Blackwell 移动专业卡详情页串到桌面规格的，按 NVIDIA 官方移动值整组更正（PRO 5000 移动 24G / 896 GB/s、PRO 4000 移动 16G / 896 GB/s 等）；RX 6300 年份由源站误标的 2012 更正为 2022；3 个详情缺失或规格自相矛盾的型号（RTX PRO 6000 Blackwell Max-Q、Quadro P4000 Max-Q、RTX 1000 Ada 移动版）直接跳过、不硬录。
- **功耗缺失如实显示「—」**：核显共享系统内存，无独立显存 / 带宽 / 功耗；19 张源站未公布功耗的老移动卡 / 矿卡 / 嵌入式卡，功耗列显示「—」并在备注说明，不再显示误导性的 0W；带宽缺失同样显示「—」。
- **跨源差异只留备注、不强行统一**：如 RX 6750 GRE 12G 表内按规格主源 6idc 详情取值 432 GB/s / 250W，AMD 中国首发官方标称 384 GB/s / 230W（16Gbps），差异在 [docs/data.md](docs/data.md) 说明；Max-Q 与同芯片标准移动版作为不同型号分别收录。
- 完整收录分布、跳过清单、带宽公式与逐条裁决见 [docs/data.md](docs/data.md)，逐条变更见 [CHANGELOG.md](CHANGELOG.md)。界面布局未变。

## v3.8 改了什么

**CPU 型号从 125 款补到 313 款（新增 188 款），解决「搜 i9 只有 2 款、搜 R5 只有 6 款」的缺型号问题；旧数据和显卡 / AI 数据一个数都没改。**

- **补齐主流型号**：i9 / i7 / i5 / i3 的 12–14 代桌面与移动版（K / KF / F / 非 K、HX / H / HS / U）、酷睿 Ultra 1 代移动、AMD R9 / R7 / R5 / R3 的 Zen2–Zen5 桌面与移动版、锐龙 AI 300 系、N100 / N95，以及 5 款中国特供（i5-12490F / 13490F / 14490F、i7-13790F / 14790F）。
- **分数全部可溯源**：188 款的多核 / 单核 / 核心 / 功耗取自 6idc CPU 榜 2027-01-01 全量 5,489 款快照（PassMark 口径），年份取详情页发布日期，没有任何估算或折算；搜「i9」「i7」「R5」「4600H」「12400F」等都能直接命中。
- **搜索修复**：早期锐龙「锐龙 7 1700 / 锐龙 5 2600 / 1600 / 锐龙 3 1200」统一改成 R7-1700 / R5-2600 / R5-1600 / R3-1200，现在搜 R5、R7、R3 不会再漏。
- **两处如实标注**：i7-14790F 数据源把发布年份误标成 2025（实际 2024 年初上市），已按 2024 录入；少数小众特供（13790F / 14490F / 14790F）榜单与详情页 PassMark 均值有 6–7% 样本差异，保留榜单值并在该行备注列出异源值。
- **功耗口径提醒**：榜单 TDP 有的型号是基础功耗、有的是最大睿频功耗（如 12900K 标 241W、13900F 标 65W），跨型号比功耗请以 Intel / AMD 官方规格为准。
- 完整取数与核验过程见 [docs/data.md](docs/data.md)，逐条变更见 [CHANGELOG.md](CHANGELOG.md)。界面布局未变，下方截图沿用 v3.7，CPU 列表已是 313 款。

## v3.7 改了什么

**把 119 款显卡和 125 款 CPU 的每一个跑分全部重新核对了一遍（三源交叉、只认原始值）：显卡跑分零误录，CPU 修正 1 条分数、1 条错误备注，另纠正 7 行显卡规格。**

- 核对方法：显卡对 TopCPU Time Spy 全榜 **627 款**逐款结构化比对；CPU 对 6idc CPU 榜全量 **5,489 款 / 55 页**，并用 PassMark 官方高端榜与单线程榜交叉；125 行 CPU 全部匹配，无一条靠估算。
- **显卡跑分零修正**：111 行与 TopCPU 逐整数一致；8 条 TopCPU 未收录的例外（3080 20G 魔改、R9 290X、GTX 780 Ti、1060 3G 笔记本、GTX 580、GTX 570、GTX 950M、HD 6970）维持 3DMark 官方结果库 / ComputerBase / B 站来源，本轮抽查页面仍可访问、数值一致。同时排除了易串的近邻型号：3080 Ti 20GB 的 19,216 ≠ 3080 20G 魔改 17,386；RX 580 的 4,347 与 GTX 580 的 850 毫无关系；R9 290 的 3,694 ≠ R9 290X 的 4,283。
- **CPU 修正 1 条分数**：速龙 II X4 640 旧值 2,115/1,224 两源均不支持，改为 6idc 当前榜 **2,269/1,213**（PassMark 官方详情页 2,295/1,214、1,873 个样本旁证）。
- **CPU 备注纠错 1 条**：奔腾 G5400 数值 3,743/2,193 本就正确，旧备注却写「按相邻档位换算估算」，已改为 6idc 原始值来源（PassMark 单线程榜 2,179 旁证）。9950X3D、Ultra 9 285K 保留与 PassMark 官方逐整数一致的 70,128/4,737、67,230/5,088，备注补上 6idc 双源值（差异 <1%）。
- **规格纠错 7 行（跑分不变，TechPowerUp / NVIDIA 官方取证）**：RTX 5070 笔记本显存 12→**8GB**、带宽 672→**384GB/s**（原误用桌面版 192bit 规格）；GTX 770 / 760 / 680 / 670 / 750 Ti 显存 4→**2GB**、GTX 660 Ti 3→**2GB**（均为公版标准容量，4GB/3GB 只是后期个别非公版）。GTX 960 4G、GT 940MX 1GB GDDR5 经核实规格正确，仅补「跑分取自同芯片其他容量样本」的说明。
- 完整核对表、跨源 2–5% 漂移说明与近邻型号对照见 [docs/data.md](docs/data.md)，逐条变更见 [CHANGELOG.md](CHANGELOG.md)。

## v3.6 改了什么

**表底 8 条「待定」显卡补录 7 条实测分，删掉打不开的 NotebookCheck 来源。**

- 补录分数全部是 3DMark Time Spy **显卡分（Graphics Score）**原始值，来源链接与异源差异逐条写在备注里：

| 型号 | 显卡分 | 来源 |
| --- | ---: | --- |
| RTX 3080 20G 魔改 | 17,386 | B站实测视频（显卡分画面；另一视频 17,084 旁证） |
| R9 290X | 4,283 | 3DMark 官方结果库 /spy/64522 |
| GTX 780 Ti | 3,029 | ComputerBase 2025-08 同尺实测榜 |
| GTX 1060 3G 笔记本 | 4,052 | 3DMark 官方库 /spy/1320859（3GB 单样本，备注标明） |
| GTX 580 | 850 | 3DMark 官方库 /spy/2015292 |
| GTX 570 | 487 | 3DMark 官方库 /spy/8478789 |
| GTX 950M | 994 | 3DMark 官方库 /spy/29809640 |

- **HD 6970 仍标待定**：它是 Cayman 老架构，只支持 DX11 Feature Level 11_0，跑不了要求 DX12 的 Time Spy；官方库和 HWBOT 都没有提交，Fire Strike 等其他测试口径不同，不能拿来顶替。
- **来源页删 1 增 2（共 12 条）**：NotebookCheck GPU 数据库链接实测 404 且 v3.4 起已无数据行引用，按「进不去就删掉」移除；新增 ComputerBase Time Spy 实测榜与哔哩哔哩实测视频两个来源。
- 顺带修正 5 个规格字段：GTX 580（1.5GB / 192 GB/s）、GTX 570（1.25GB / 152 GB/s）、GTX 1060 3G 笔记本（3GB）、RTX 3080 20G 魔改（20GB）、GTX 780（3GB），均按 TechPowerUp / NVIDIA 官方规格页与 3DMark 结果页更正。

补录后的表底（GTX 950M / 580 / 570 已出分，HD 6970 是唯一待定行）：

![v3.6 表底补录与唯一待定行](screenshots/desktop_v36_pending.png)

中段补录行（GTX 1060 3G 笔记本 4,052、GTX 780 Ti 3,029；GTX 780 显存同步更正为 3G）：

![v3.6 中段补录行](screenshots/desktop_v36_mid.png)

## v3.5 改了什么

**去掉「跑分日期」列。**

- 那一列从上线起记的就是同一个日期（该站不提供每条跑分的测试日期，只有取数快照日），每行都是 `2026-12-30` 或 `—`，等于占了一列却不提供任何区分度，本版直接删掉，表格回到 10 字段。
- 取数快照日 **2026-12-30** 仍然保留在「数据来源」页的 TopCPU 条目与底部口径说明里，可追溯性不受影响。
- 数据、桌面版、安卓版、`check_data.py` 校验、双端测试同步回退；显卡分与排序与 v3.4 完全一致。

## v3.4 改了什么

**显卡分整列改取 topcpu.net 的 3DMark Time Spy 排行榜原始值，并新增「跑分日期」列。**

- **单一来源**：全部有分的显卡行都来自 `https://www.topcpu.net/gpu-r/3dmark-time-spy`（3DMark Time Spy GPU 性能排行榜，627 款：桌面卡、笔记本卡、核显、专业卡同榜）。型号对不上的不做换算、不拿相邻型号顶替。
- **跑分日期**（v3.5 已删）：新增一列 `跑分日期`，记本次抓取该榜的日期 **2026-12-30**。该站不提供每条跑分的测试日期，所以这一列是「取数快照日」，不是各卡的测试日；待定行显示 `—`。
- **实测 111 行、待定 8 行**：仅剩 8 条查不到：`RTX 3080 20G 魔改`（魔改卡无公开分）、`R9 290X`、`GTX 780 Ti`、`GTX 580`、`GTX 570`、`HD 6970`、`GTX 950M`、`GTX 1060 3G 笔记本`（topcpu 只有前代或 6G 版本）。这 8 行分数留空、标签「待定」，备注逐条写清为什么以及为什么不拿近邻型号替代。
- **几处明显变化**：RTX 5090 49,846→46,923、RX 7900 XT 27,981→26,829、RX 6900 XT 18,528→20,764、RX 6800 XT 17,424→19,329、GTX 980 Ti 5,058→5,789、RTX 2060 7,631→7,572；原来待定的 RX 9060（14,259）、RX Vega 56（6,783）、GTX 980（4,362）、R9 390（3,964）、GTX 780（2,790）、核显 760M（2,416）、RTX 3070 笔记本（10,480）、RTX 5050 笔记本（9,466）等这次都拿到了原始分。
- **口径**：桌面与笔记本现在同榜同源，不再有「桌面单机实测 vs 笔记本均值」的精度差。分档阈值不变。

## v3.3 改了什么

**显卡分只留能查到的原始值，查不到的一律标「待定」，不再自己折算。**

- **判定标准**：一行要么有公开的 3DMark Time Spy 显卡分（chiptier 桌面天梯榜 / NotebookCheck 实测库，后者带 min–avg–median–max 与样本数），要么标「待定」并写明理由，**没有第三种状态**。
- **实测 95 行**：桌面 NVIDIA/AMD 55 行（chiptier 原始值）＋ Intel 10 行与 GTX 980 Ti / 970 / 1080 Ti / GT 1030 / R9 290X / RX Vega 64 / GTX 680 2,068 / R9 280X 2,210 / GTX 950M 971（NotebookCheck 中位数，样本少）＋ 笔记本 20 余行（NotebookCheck 均值，如 RTX 5090 笔记本 23,952（n=1，19,216–26,212）、4090 笔记本 20,950、4080 笔记本 17,764、4060 笔记本 9,943（n=56）、3060 笔记本 8,057（n=49）、2060 笔记本 6,206（n=41）、1060 笔记本 3,601（n=20）、780M 核显 2,659（n=81）、8060S 核显 10,970（n=15））。
- **待定 24 行**：GTX 780/780 Ti/770/760/750 Ti/950/960/980、GTX 570/580/670/660 Ti、RX 480/5700 XT/Vega 56/R9 390/HD 6970/HD 7970 GHz、RX 9060、RTX 3070/5050/3050 笔记本、GTX 1050 Ti 笔记本、GTX 1060 3G 笔记本、核显 760M 等——NotebookCheck 对应页面没有 Time Spy 区块（老卡只有综合 Performance Rating），天梯榜也未收录；这些行分数留空，程序里显示 `待定 N/A`、档位显示 `待定`，排序沉底，**不用任何系数补值**。
- 显卡分档阈值不变（`[0,4000,9000,15000,21000,30000,36000]`）。

## v3.2 改了什么

**显卡分全部换实测：桌面 NVIDIA/AMD 55 行按 3DMark Time Spy 显卡分原始值重录，废弃 ×0.76 统一系数。**

- **起因是一处明显反了的排序**：表里 `GTX 980 Ti` 记 6,000、`RTX 2060` 记 5,780，980 Ti 居然排在 2060 前面。实测反着来——NotebookCheck 上 980 Ti 的 Time Spy Graphics 是 **5,058**，RTX 2060（台式）是 **7,631**，2060 快约 51%。
- **根因有两层**：老卡那几行（980 Ti、980、970、780 Ti…）不是实测，是按「核心数 × 频率」算出来的，天生虚高；2060 这类现代卡又被 v3.0 的 ×0.76 统一系数压了 24%。一个虚高一个被压低，正好把顺序掀翻。
- **桌面 NVIDIA/AMD 55 行改取 chiptier 桌面天梯榜的 3DMark TimeSpy 显卡分原始值**（83 款桌面卡，2026-11 更新）：RTX 5090 49,846 ｜ 4090 36,823 ｜ 4070 18,157 ｜ 2060 7,631 ｜ 1070 6,383 ｜ 1080 Ti 10,034。
- **GTX 980 Ti 单列取 NotebookCheck 实测 5,058**（Asus Strix 980 Ti + i7-4790K）——它不在天梯榜覆盖范围，但正是这次被质疑的那一行。
- **废弃 ×0.76 统一系数**：显卡分不再做任何整体缩放，桌面行一律用测试平台原始分。笔记本 28 行按同一口径还原（如 RTX 4090 笔记本 15,580 → 20,500），程序里保留「折算」标签，与实测行可区分。
- **显卡分档阈值随之重设**：`[0,4000,9000,15000,21000,30000,36000]`（原 `[0,3000,7000,13000,21000,31000,40000]` 是按被压低 24% 的旧分布定的）。
- **数据来源页新增 chiptier 桌面天梯榜**（现共 10 个站点）。
- **仍未实测的部分**：2026 年之前的老卡中，Vega 64/56、R9 390/290X、GTX 9xx/7xx/6xx/580 等 20 余行查不到公开 Time Spy 原始值，保留原量级数并统一打「折算」标签，不与实测行混为一谈。

## v3.1 改了什么

**显卡数据修订：Intel 全部 10 行改用 NotebookCheck 实测值，并删掉 1 条查不到来源的核显行。**

- **查出并修掉一处排序错误**：Arc A770 记 6,310，居然排在同代 Arc A750（13,000）下面。原因是 A770 那行还是 v2.x 的旧值乘了统一系数，而 A750 是手填的实测值，两套口径混在一起。
- **Intel 10 行全部按 NotebookCheck 的 3DMark Time Spy Graphics 实测重录**，备注写清样本数：A770 13,850（13,779–13,953，n=3）｜A750 12,476｜A580 10,656｜A380 3,915｜B580 14,650｜B570 12,627｜核显 140V 3,992（28W）｜核显 130V 2,666（2,413–2,877，n=4）｜Iris Xe 96EU 1,561（n=218）｜UHD 620 389（299–797，n=88）。
- **删除**「核显 Arc 4 核（Ultra 200S）」1 行：公开来源查不到该核显的 Time Spy 实测，按不估算原则下架，显卡条数 120 → 119。
- **数据来源页新增 NotebookCheck**（现共 9 个站点）：它是本表唯一能逐款给出样本数与 min/max 的 GPU 实测来源，后续可把全表逐步迁到这套值上。

## v3.0 改了什么

- **CPU 口径换成四个数**：单核成绩 + 多核成绩 + 核心数 + 功耗，并拆成「CPU 单核榜」「CPU 多核榜」两个分区（同一份数据，排序与条形图分别按单核、多核算）
- **显卡口径换成四个数**：3DMark 跑分 + 显存 + 带宽 + 功耗
- **取消可信度 A/B/C**：分数一律取测试平台原始值，不再分等级；筛选栏里的可信度整组删除
- **全表重新核对**：CPU 125 条逐条按天梯排行榜当前页面重录（旗舰两行改取 PassMark 官方值），GPU 120 条逐条对 3DMark 公开平均重核，并修正了此前偏高的顶卡与偏低的 Arc 系

每个版本改了什么，见 [CHANGELOG.md](CHANGELOG.md)；数据口径与复核过程见 [docs/data.md](docs/data.md)。

## 功能

- **五个分区**：显卡 GPU（534 款）｜CPU 单核榜（313 款）｜CPU 多核榜（同一份数据）｜AI 算力卡（24 款）｜数据来源（12 个站点）
- **同尺混排**：台式和笔记本不分页，同一个榜单里按本榜主分排序
- **跑分口径**：显卡 = 3DMark Time Spy 显卡分；CPU 多核 = PassMark CPU Mark，CPU 单核 = PassMark Thread Rating（均取自天梯排行榜 rank.6idc.com，与 PassMark 官方同口径）；AI 卡用 BF16 密集算力 + 显存 + 带宽
- **规格列**：显卡列显存（GB）/ 带宽（GB/s）/ 功耗（W）；CPU 列核心数 / 功耗（W）
- **档位标签**：集显·偏低 / 入门 / 中低 / 中端 / 中高 / 高端 / 旗舰；三张榜各有自己的阈值（显卡 4000/9000/15000/21000/30000/36000，单核 1500/2300/3100/4000/4500/4800，多核 5000/10000/18000/30000/45000/60000）
- **标签徽标**：`常用至强` `中国特供` `老卡` `老卡·折算` `魔改` `早年` `核显` `专业卡`
- **备注**：有 `⋯` 的行鼠标悬停可看补充说明（阉割点、共享显存、跨源排序冲突等）
- **筛选与搜索**：平台（台式 / 笔记本）、厂商（NVIDIA / AMD / Intel / 华为，带品牌色点）；关键词支持型号、显卡 / CPU 分数、显存 / 带宽 / 功耗（含 `256gb/s`、`185瓦` 等带单位写法）、档位（旗舰 / 入门…）、中文品牌（英伟达 / 英特尔 / 超威）与 CPU 产品线（锐龙 / 酷睿）
- **排序**：成绩高→低、低→高、年份新→旧、功耗低→高
- **倍数对比**：点最多 4 行，以第一行为基准显示 `2.35×`
- **零依赖**：桌面版只用 Python 标准库 tkinter；手机版只依赖 Flutter SDK 本身

收录规模：**534 款显卡** + **313 款 CPU**（其中 31 款常用至强）+ **24 款 AI 算力卡** + **12 个数据来源**。

## 分区与标签怎么分

| 分区 | 包含什么 | 标签规则 |
| --- | --- | --- |
| 显卡 GPU | 全部 534 条，含桌面 / 笔记本 / 核显 / 专业卡，老款 DX11 卡、5090D 等特供卡、3080 20G 与 P104/P106 矿卡魔改 | `老卡`（DX11 时代）｜`老卡·折算`（Fermi / HD 6000 系无 DX12，按规格折算，不能与实测混比）｜`中国特供`｜`魔改`｜`核显`｜`专业卡`（RTX PRO / Quadro / Tesla 等工作站与专业计算卡） |
| CPU 单核榜 / 多核榜 | 同一份 313 条：消费级 + 31 款常用至强 + 55 条早年平台 | `常用至强`（二手市场常见）｜`早年`（2018 年及更早的平台） |
| AI 算力卡 | 24 条，字段不同：类别 / BF16 算力 / 显存 / 带宽 | 类别：`数据中心`｜`工作站`｜`特供`｜`消费卡` |
| 数据来源 | 12 条，写明每个站拿了什么数据、口径差在哪 | —— |

**为什么要分单核榜、多核榜**：PassMark 的多核分是**多核吞吐**，12 核的 2014 年至强能和 2020 年的 8 核移动 U 打平多核，但单核差一半，游戏和日常响应完全不是一回事。三行实测（6idc 与 PassMark 官方互差 ≤2%）：

| 型号 | 多核 | 单核 | 说明 |
| --- | --- | --- | --- |
| 至强 E5-2680 v3（2014，12 核 DDR3） | 14,909 | 1,799 | 6idc 14,909｜PassMark 官方 14,731 |
| R7-1700（原锐龙 7 1700，2017，8 核） | 14,798 | 1,996 | 6idc 14,798｜PassMark 官方 14,718 |
| i7-10875H（2020，笔记本 8 核） | 14,618 | 2,707 | 6idc 14,618｜PassMark 官方 14,332 |

多核三家几乎一样，单核 i7-10875H 是 E5-2680 v3 的 1.5 倍——所以看游戏、看桌面响应按单核榜排；看渲染、压缩、虚拟机这类能跑满全部核心的活，按多核榜排。

**至强为什么只留 31 款**：v2.0 曾把 224 款至强全量收进独立分区，但可扩展至强（Bronze/Silver/Gold/Platinum）、W-3300、W5/W7/W9 这些企业型号对个人装机基本无意义，反而把处理器总榜刷成服务器型号列表。v2.1 起只保留 E3-12xx v2–v6、E5-26xx v2–v4、至强 E-21xx/22xx、W-21xx 这类二手市场真正在用的型号。

## 目录结构

```
├── data/hardware.json        # 唯一数据源：显卡 / CPU / AI 表 + 来源 + 分档阈值
├── desktop/hardware_compare.py  # 桌面版（Windows，Tkinter 单文件）
├── android/                  # 手机版（Flutter 工程，lib/main.dart 为全部界面代码）
├── tools/
│   ├── sync_data.py          # 把 JSON 回写进两个前端的内联数据表（含来源表）
│   └── check_data.py         # 数据完整性检查（CI 用）
├── screenshots/
├── CHANGELOG.md              # 更新记录（每版改了什么）
└── docs/data.md              # 跑分口径、数据来源与 v3.0 复核记录
```

## 快速开始

### 桌面版（Windows）

```powershell
python desktop/hardware_compare.py
```

打包为单文件 exe（需要 `pip install pyinstaller`）：

```powershell
python -m PyInstaller --noconfirm --onefile --windowed --name "硬件性能对照" desktop/hardware_compare.py
```

### 手机版（Android）

```bash
cd android
flutter pub get
flutter build apk --release
```

需要 Flutter 3.35+ / Dart 3.9+（当前开发环境 Flutter 3.50.4），minSdk 24。

## 数据怎么来的

`data/hardware.json` 是唯一真源，两个前端的内联表由脚本生成，**改数据只改 JSON**：

```bash
python3 tools/sync_data.py           # 回写 desktop/*.py 和 android/lib/main.dart
python3 tools/sync_data.py --check   # 校验两边是否与 JSON 一致（CI 会跑）
python3 tools/check_data.py          # 字段数量、单核<多核、带宽上限、标签、来源
```

### 两套口径（v3.0）

| 类别 | 字段 | 基准 | 来源 |
| --- | --- | --- | --- |
| 显卡 | 跑分 / 显存 / 带宽 / 功耗 | 3DMark Time Spy 显卡分 + 官方规格 | 跑分取 3DMark 公开平均；规格取天梯排行榜显卡详情页，带宽按 位宽÷8×等效速率 |
| CPU | 单核 / 多核 / 核心数 / 功耗 | PassMark Thread Rating + CPU Mark | 天梯排行榜 CPU 榜（5,489 款，2026-12-31 全量 55 页）逐条录入，与 PassMark 官方交叉核对 |
| AI 算力卡 | BF16 算力 / 显存 / 带宽 | BF16 密集算力 | NVIDIA / AMD / 华为官方规格 |

除此之外还有：

- 受功耗墙、散热、驱动影响，实际有 **±10%** 浮动，笔记本更明显（同型号 130W 和 60W 能差两成）
- 核显无独立显存，带宽列显示「—」，跑分随内存频率与通道数浮动更大
- 同一型号的台式/笔记本版本被拆成两条独立记录（如 `RTX 4060` 与 `RTX 4060 笔记本 140W`）
- **至强按单路 1P 取值**：双路整机约为表内分数的 1.7–1.9 倍，不单独列行
- **特供卡单列**：`RTX 5090D`、`RTX 5090D V2`（24G / 384bit / 1344GB/s）、`RTX 4090D`、`H20`、`A800 / H800`，备注写明阉割点
- **显卡不用 PassMark G3D**：G3D 顶级卡会挤成一团、老卡偏宽松，只用于排序核对

详见 [docs/data.md](docs/data.md)。如果手上有更准的实测数据，欢迎提 PR 直接改 JSON——只要能贴出来源，比现在的数值更可信就合并。

## 为什么不做成网页 / App Store 应用

- 桌面版坚持**双击即开**，不联网、不装运行时、不写注册表
- 手机版坚持**离线**，跑分表打进 APK，不请求任何接口

## English

A tiny offline hardware comparison tool: desktop GPUs vs laptop GPUs, desktop CPUs vs mobile CPUs on one scoring scale (3DMark Time Spy Graphics / PassMark CPU Mark + Thread Rating), plus an AI-accelerator table (BF16 dense TFLOPS / VRAM / bandwidth) and an in-app "Data sources" page listing every site used and how its scale differs. CPU has separate single-thread and multi-thread leaderboards. China-market cut-down cards (RTX 5090D, 5090D V2, 4090D, H20, A800, H800) are flagged with their reduced specs. Two frontends (Windows Tkinter, Android Flutter) sharing one dataset in `data/hardware.json`. Scores are rounded approximations of published averages (±10% in practice). MIT licensed, contributions welcome.

## 许可

[MIT](LICENSE)。跑分数据本身属于公开事实性数据，欢迎在保留出处的前提下自由使用。
