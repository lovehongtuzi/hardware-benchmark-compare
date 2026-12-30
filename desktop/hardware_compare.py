# -*- coding: utf-8 -*-
"""硬件性能对照表 · 桌面版
台式与笔记本同尺对比：显卡 / CPU 两个标签页，支持搜索、平台与厂商筛选、排序、多选倍数对比。
v2.2：CPU 全表加「单核」列（PassMark Thread Rating），并重定档位阈值（5000/12000/22000/33000/48000）；
      起因：总分只反映多核吞吐，2014 年的 12 核至强能与 2020 年的 8 核移动 U 打平总分，但单核差一半；
v2.1：去掉至强分区（冷门至强整表删除，只留 31 款常用至强并进总榜）；CPU 口径改为 PassMark CPU Mark
      （取自天梯排行榜 rank.6idc.com，与 PassMark 官方同口径），新增「数据来源」分区把各站链接放进程序；
v2.0：四个分区（显卡 / 处理器 / 至强 / AI 算力卡）——常用至强并入总榜、冷门至强只在至强专表；
      补入早年显卡与早年 CPU（i3/i5/i7 一代起）、中国特供阉割卡（5090D / 5090D V2 / 4090D）、AI 算力卡专表（算力+显存+带宽）；
      每行带标签与备注（鼠标悬停可见）；
v1.5：每行加可信度分级（A 多源实测 / B 公开平均 / C 模型估算），可按可信度筛选，并校正 4 条 E5 v3 单调性；
v1.4：补入 224 款至强（Xeon）CPU（E3/E5/可扩展/至强 E/至强 W，按单路取值）；v1.3：指数改为跑分（显卡 3DMark Time Spy、CPU Cinebench R23）；v1.2 补齐 AMD RDNA3/RDNA4、Intel Arc A/B 系独显与两代核显；CPU 补齐 Zen5(9000 系)、
      锐龙 AI 300、Arrow Lake-S/HX/H、Lunar Lake，可按厂商（NVIDIA / AMD / Intel）筛选。
"""
import os
import sys

try:
    import ctypes
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

import tkinter as tk
from tkinter import ttk
import tkinter.font as tkfont

APP = "硬件性能对照表"
VERSION = "2.2"

BG = "#eef1f5"
CARD = "#ffffff"
INK = "#161a20"
SUB = "#4b5563"
MUT = "#8892a0"
LINE = "#e2e7ee"
DT = "#2f6fed"
DT_SOFT = "#e8f0fe"
NB = "#e07b1a"
NB_SOFT = "#fdf0e3"
SEL = "#eef4ff"
BAR_TRACK = "#eef1f5"

BRAND = {
    "华为": "#7a6a5f",
    "NVIDIA": "#4d8c1f",
    "AMD": "#c8102e",
    "Intel": "#0a6cd6",
}

TIER_COLOR = {
    "集显": "#5b93f5",
    "入门": "#3fae8f",
    "中低": "#d9a13a",
    "中端": "#d4695c",
    "中高": "#8a5cd6",
    "高端": "#a8558f",
    "旗舰": "#c04a8a",
}

CONF = {
    "A": ("#2f7d5f", "实测·多源一致"),
    "B": ("#7b8698", "公开平均"),
    "C": ("#c2703a", "模型估算"),
}

TAG_COLOR = {
    "常用至强": "#2f7d5f",
    "冷门至强": "#6b7280",
    "中国特供": "#c2703a",
    "老卡": "#7b8698",
    "老卡·折算": "#a0685a",
    "魔改": "#8a5cd6",
    "早年": "#7b8698",
    "核显": "#7b8698",
}

AI_KIND_COLOR = {
    "数据中心": "#2f6fed",
    "工作站": "#8a5cd6",
    "特供": "#c2703a",
    "消费卡": "#7b8698",
}

# ---------------------------------------------------------------- 数据
# [型号, 平台, 跑分, 年份, 厂商, 可信度, 标签, 备注]
# AI 算力卡：[型号, 类别, BF16 算力, 显存GB, 带宽GB/s, 年份, 厂商, 可信度, 备注]
# 由 tools/sync_data.py 从 data/hardware.json 生成，请勿手工改动此列表
GPU = [
    ("RTX 5090", "台式", 58000, 2025, "NVIDIA", "A", "", ""),
    ("RTX 5090D", "台式", 56500, 2025, "NVIDIA", "B", "中国特供", "2025-01 中国特供版：AI TOPS 2375（原版 3352），显存仍 32GB/512bit，CUDA 21760 不变；游戏图形分接近原版"),
    ("RTX 5090D V2", "台式", 53000, 2025, "NVIDIA", "C", "中国特供", "2025-08 起的 D v2：显存 24GB/384bit/1344GB/s（原版 32GB/512bit/1792GB/s），AI TOPS 2375；CUDA 仍 21760，游戏分略降"),
    ("RTX 4090", "台式", 46000, 2022, "NVIDIA", "A", "", ""),
    ("RTX 4090D", "台式", 43500, 2024, "NVIDIA", "B", "中国特供", "中国特供：CUDA 14592（原版 16384），AI TOPS 1177（原版 1321），游戏图形分约低 5–8%"),
    ("RTX 5080", "台式", 40000, 2025, "NVIDIA", "A", "", ""),
    ("RTX 4080", "台式", 36500, 2022, "NVIDIA", "A", "", ""),
    ("RTX 5070 Ti", "台式", 33000, 2025, "NVIDIA", "A", "", ""),
    ("RX 9070 XT", "台式", 30000, 2025, "AMD", "A", "", "6idc 排序与本站相反（RX 9070 XT 26,817.0 / RX 7900 XTX 31,241.0），以 Time Spy 为准"),
    ("RX 7900 XTX", "台式", 29000, 2022, "AMD", "A", "", "6idc 排序与本站相反（RX 9070 XT 26,817.0 / RX 7900 XTX 31,241.0），以 Time Spy 为准"),
    ("RTX 4070 Ti", "台式", 28500, 2023, "NVIDIA", "A", "", ""),
    ("RX 9070", "台式", 27500, 2025, "AMD", "A", "", ""),
    ("RTX 4070 Super", "台式", 26500, 2024, "NVIDIA", "A", "", ""),
    ("RTX 3090", "台式", 26000, 2020, "NVIDIA", "A", "", ""),
    ("RTX 5070", "台式", 26000, 2025, "NVIDIA", "A", "", ""),
    ("RTX 5090 笔记本", "笔记本", 25600, 2025, "NVIDIA", "B", "", ""),
    ("RX 9070 GRE", "台式", 25500, 2025, "AMD", "A", "", "6idc 排序与本站相反（RX 9070 GRE 22,714.0 / RX 7900 XT 29,023.0），以 Time Spy 为准"),
    ("RX 7900 XT", "台式", 25000, 2022, "AMD", "A", "", "6idc 排序与本站相反（RX 9070 GRE 22,714.0 / RX 7900 XT 29,023.0），以 Time Spy 为准"),
    ("RX 6950 XT", "台式", 22500, 2022, "AMD", "A", "", ""),
    ("RTX 4070", "台式", 22000, 2023, "NVIDIA", "A", "", ""),
    ("RTX 3080 10G", "台式", 21500, 2020, "NVIDIA", "A", "", ""),
    ("RTX 3080 20G 魔改", "台式", 21500, 2020, "NVIDIA", "C", "魔改", "非公版魔改卡（20GB 显存），按同核心公版水平估值"),
    ("RX 6900 XT", "台式", 21500, 2020, "AMD", "A", "", ""),
    ("RX 7900 GRE", "台式", 21000, 2024, "AMD", "A", "", ""),
    ("RTX 4090 笔记本", "笔记本", 20500, 2023, "NVIDIA", "B", "", ""),
    ("RTX 5080 笔记本", "笔记本", 19500, 2025, "NVIDIA", "B", "", ""),
    ("RX 6800 XT", "台式", 19500, 2020, "AMD", "A", "", ""),
    ("RTX 5060 Ti 16G", "台式", 19000, 2025, "NVIDIA", "A", "", ""),
    ("RX 7800 XT", "台式", 19000, 2023, "AMD", "A", "", ""),
    ("RTX 5060 Ti 8G", "台式", 18500, 2025, "NVIDIA", "A", "", ""),
    ("RTX 5070 Ti 笔记本", "笔记本", 18500, 2025, "NVIDIA", "B", "", ""),
    ("RTX 4080 笔记本", "笔记本", 17500, 2023, "NVIDIA", "B", "", ""),
    ("RX 6800", "台式", 17500, 2020, "AMD", "A", "", ""),
    ("RTX 3070", "台式", 17000, 2020, "NVIDIA", "A", "", ""),
    ("RTX 4060 Ti 8G", "台式", 16500, 2023, "NVIDIA", "A", "", ""),
    ("RTX 5060", "台式", 16500, 2025, "NVIDIA", "A", "", ""),
    ("RX 7700 XT", "台式", 16000, 2023, "AMD", "A", "", ""),
    ("RX 9060 XT 16G", "台式", 16000, 2025, "AMD", "A", "", ""),
    ("RTX 5070 笔记本", "笔记本", 15500, 2025, "NVIDIA", "B", "", ""),
    ("RTX 3060 Ti", "台式", 14500, 2020, "NVIDIA", "A", "", ""),
    ("RX 6750 XT", "台式", 14500, 2022, "AMD", "A", "", ""),
    ("RTX 4070 笔记本", "笔记本", 14000, 2023, "NVIDIA", "B", "", ""),
    ("RX 9060", "台式", 14000, 2025, "AMD", "A", "", ""),
    ("RTX 4060", "台式", 13500, 2023, "NVIDIA", "A", "", ""),
    ("RX 6700 XT", "台式", 13500, 2021, "AMD", "A", "", ""),
    ("RTX 5050", "台式", 13000, 2025, "NVIDIA", "A", "", ""),
    ("RTX 5060 笔记本", "笔记本", 13000, 2025, "NVIDIA", "B", "", ""),
    ("RTX 3070 笔记本", "笔记本", 12500, 2021, "NVIDIA", "B", "", ""),
    ("RX 6650 XT", "台式", 12000, 2022, "AMD", "A", "", ""),
    ("GTX 1080 Ti", "台式", 12000, 2017, "NVIDIA", "A", "老卡", "Pascal 长寿命卡，二手中坚"),
    ("RTX 4060 笔记本 140W", "笔记本", 11500, 2023, "NVIDIA", "B", "", ""),
    ("RX 5700 XT", "台式", 11500, 2019, "AMD", "A", "老卡", "RDNA1，驱动后期才稳定"),
    ("RTX 3060 12G", "台式", 11300, 2021, "NVIDIA", "A", "", ""),
    ("RX 7600", "台式", 11000, 2023, "AMD", "A", "", ""),
    ("RTX 2060", "台式", 10000, 2019, "NVIDIA", "B", "", ""),
    ("RX 6600", "台式", 10000, 2021, "AMD", "A", "", ""),
    ("Arc B580", "台式", 10000, 2025, "Intel", "A", "", ""),
    ("RTX 3050 8G", "台式", 9600, 2022, "NVIDIA", "A", "", ""),
    ("RTX 3060 笔记本 130W", "笔记本", 9600, 2021, "NVIDIA", "B", "", ""),
    ("RTX 5050 笔记本", "笔记本", 9500, 2025, "NVIDIA", "B", "", ""),
    ("GTX 1080", "台式", 9500, 2016, "NVIDIA", "A", "老卡", ""),
    ("GTX 1660 Super", "台式", 9000, 2019, "NVIDIA", "A", "", ""),
    ("Arc B570", "台式", 9000, 2025, "Intel", "A", "", ""),
    ("RX Vega 64", "台式", 8900, 2017, "AMD", "B", "老卡", "HBM2，功耗高"),
    ("RTX 2060 笔记本", "笔记本", 8300, 2019, "NVIDIA", "B", "", ""),
    ("Arc A770 16G", "台式", 8300, 2022, "Intel", "A", "", ""),
    ("GTX 1070", "台式", 8000, 2016, "NVIDIA", "A", "老卡", "矿卡重灾区，二手注意"),
    ("GTX 980 Ti", "台式", 7900, 2015, "NVIDIA", "B", "老卡", ""),
    ("RX Vega 56", "台式", 7900, 2017, "AMD", "B", "老卡", "HBM2，功耗高"),
    ("GTX 1660", "台式", 7700, 2019, "NVIDIA", "A", "", ""),
    ("GTX 1660 Ti 笔记本", "笔记本", 7600, 2019, "NVIDIA", "B", "", ""),
    ("Arc A750", "台式", 7500, 2022, "Intel", "A", "", ""),
    ("RTX 3050 笔记本 95W", "笔记本", 7400, 2021, "NVIDIA", "B", "", ""),
    ("核显 Radeon 8060S（Strix Halo）", "笔记本", 6500, 2025, "AMD", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
    ("Arc A580", "台式", 6500, 2023, "Intel", "A", "", ""),
    ("GTX 980", "台式", 6500, 2014, "NVIDIA", "B", "老卡", ""),
    ("GTX 1650", "台式", 6300, 2019, "NVIDIA", "A", "", "6idc 排序与本站相反（GTX 1650 7,875.0 / R9 390 8,874.0），以 Time Spy 为准"),
    ("R9 390", "台式", 5800, 2015, "AMD", "B", "老卡", "6idc 排序与本站相反（GTX 1650 7,875.0 / R9 390 8,874.0），以 Time Spy 为准"),
    ("GTX 1060 6G", "台式", 5700, 2016, "NVIDIA", "B", "", ""),
    ("RX 580 8G", "台式", 5700, 2017, "AMD", "A", "老卡", "矿卡极多，二手价低"),
    ("GTX 1650 笔记本", "笔记本", 5500, 2019, "NVIDIA", "B", "", ""),
    ("GTX 970", "台式", 5500, 2014, "NVIDIA", "A", "老卡", "4GB 显存门事件型号；至今仍是二手主力"),
    ("R9 290X", "台式", 5400, 2013, "AMD", "B", "老卡", "发热大户，二手需看风扇"),
    ("RX 480 8G", "台式", 5400, 2016, "AMD", "A", "老卡", "矿卡极多"),
    ("GTX 1060 3G", "台式", 5100, 2016, "NVIDIA", "B", "", ""),
    ("GTX 1060 6G 笔记本", "笔记本", 5000, 2017, "NVIDIA", "B", "", ""),
    ("GTX 780 Ti", "台式", 4900, 2013, "NVIDIA", "B", "老卡", ""),
    ("GTX 1050 Ti 4G", "台式", 4600, 2016, "NVIDIA", "B", "", ""),
    ("GTX 1060 3G 笔记本", "笔记本", 4600, 2017, "NVIDIA", "B", "", ""),
    ("Arc A380", "台式", 4600, 2022, "Intel", "A", "", ""),
    ("GTX 780", "台式", 4500, 2013, "NVIDIA", "B", "老卡", ""),
    ("核显 Radeon 890M", "笔记本", 4000, 2024, "AMD", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
    ("GTX 770", "台式", 3900, 2013, "NVIDIA", "B", "老卡", ""),
    ("GTX 1050 Ti 笔记本", "笔记本", 3800, 2017, "NVIDIA", "B", "", ""),
    ("GTX 1050 2G", "台式", 3700, 2016, "NVIDIA", "B", "", ""),
    ("R9 280X", "台式", 3500, 2013, "AMD", "C", "老卡", "7970 换皮"),
    ("HD 7970 GHz", "台式", 3400, 2012, "AMD", "C", "老卡", "GCN 一代，样本少，折算值"),
    ("核显 Arc 140V", "笔记本", 3300, 2024, "Intel", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
    ("GTX 960 4G", "台式", 3300, 2015, "NVIDIA", "B", "老卡", "老卡，驱动已停更"),
    ("GTX 760", "台式", 3300, 2013, "NVIDIA", "B", "老卡", "二手常见入门卡"),
    ("GTX 1050 笔记本", "笔记本", 3100, 2017, "NVIDIA", "B", "", ""),
    ("核显 Radeon 780M", "笔记本", 3000, 2023, "AMD", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
    ("GTX 680", "台式", 3000, 2012, "NVIDIA", "B", "老卡", "Kepler 旗舰；驱动已停更，取稳定期社区均值"),
    ("GTX 580", "台式", 2800, 2010, "NVIDIA", "C", "老卡·折算", "Fermi 不支持 DX12，Time Spy 测不了；此数为按规格折算的估算值"),
    ("核显 Arc 130V", "笔记本", 2600, 2024, "Intel", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
    ("GTX 950", "台式", 2600, 2015, "NVIDIA", "B", "老卡", "老卡，驱动已停更"),
    ("GTX 670", "台式", 2600, 2012, "NVIDIA", "C", "老卡", "样本少，按 680 同架构折算"),
    ("GTX 660 Ti", "台式", 2400, 2012, "NVIDIA", "C", "老卡", "样本少，折算值"),
    ("GTX 570", "台式", 2400, 2010, "NVIDIA", "C", "老卡·折算", "同上，折算估算值"),
    ("核显 Radeon 760M", "笔记本", 2300, 2023, "AMD", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
    ("HD 6970", "台式", 2200, 2010, "AMD", "C", "老卡·折算", "同上，折算估算值；6idc 排序与本站相反（HD 6970 2,832.0 / GTX 750 Ti 3,904.0），以 Time Spy 为准"),
    ("GTX 750 Ti", "台式", 2100, 2014, "NVIDIA", "B", "老卡", "老卡，驱动已停更；6idc 排序与本站相反（HD 6970 2,832.0 / GTX 750 Ti 3,904.0），以 Time Spy 为准"),
    ("GTX 960M", "笔记本", 2100, 2015, "NVIDIA", "B", "老卡", "老卡，驱动已停更"),
    ("GTX 950M", "笔记本", 1900, 2015, "NVIDIA", "B", "老卡", "老卡，驱动已停更"),
    ("MX150 25W", "笔记本", 1900, 2017, "NVIDIA", "B", "", ""),
    ("GT 1030", "台式", 1500, 2017, "NVIDIA", "B", "", ""),
    ("GT 940MX GDDR5", "笔记本", 1500, 2016, "NVIDIA", "B", "", ""),
    ("核显 Arc 4 核（Ultra 200S）", "笔记本", 1300, 2024, "Intel", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
    ("核显 Iris Xe 96EU", "笔记本", 1100, 2020, "Intel", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
    ("核显 UHD 620", "笔记本", 400, 2017, "Intel", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
]

CPU = [
    ("R9-9950X3D", "台式", 70128, 2025, "AMD", "B", "", "Zen5 双 CCD + 3D V-Cache，游戏与多核双修；功耗高，需好散热", 4737),
    ("酷睿 Ultra 9 285K", "台式", 67230, 2024, "Intel", "B", "", "Arrow Lake 旗舰，多核退步、能效提升；需 Z890 平台", 5088),
    ("R9-9950X", "台式", 66018, 2024, "AMD", "B", "", "Zen5 16 核 32 线程，14700K 级多核的换代；AM5 平台", 4726),
    ("R9-7950X", "台式", 62455, 2022, "AMD", "B", "", "Zen4 16 核，二手性价比高；注意 DDR5 与散热", 4250),
    ("酷睿 Ultra 7 265K", "台式", 58840, 2024, "Intel", "B", "", "Arrow Lake 20 核，游戏略逊 14 代 i7，能效更好", 4929),
    ("i9-14900K", "台式", 58653, 2023, "Intel", "B", "", "14 代旗舰，频率高、功耗大；需 360 水冷，注意缩肛风险", 4689),
    ("i9-13900K", "台式", 58562, 2022, "Intel", "B", "", "13 代旗舰，与 14900K 差距很小，二手更便宜", 4592),
    ("R9-9955HX", "笔记本", 57413, 2025, "AMD", "B", "", "笔记本 Zen5 16 核，HX 平台功耗墙决定实际成绩", 4393),
    ("酷睿 Ultra 9 275HX", "笔记本", 56436, 2025, "Intel", "B", "", "笔记本 Arrow Lake-HX 旗舰，受整机功耗限制", 4693),
    ("R9-9900X", "台式", 54635, 2024, "AMD", "B", "", "Zen5 12 核，游戏略逊 X3D，多核够用", 4671),
    ("R9-7945HX", "笔记本", 54573, 2023, "AMD", "B", "", "笔记本 Zen4 16 核，接近台式 7900X 的多核", 4008),
    ("酷睿 Ultra 7 255HX", "笔记本", 49325, 2025, "Intel", "B", "", "笔记本 HX 20 核，长时间负载会掉频", 4537),
    ("i7-13700K", "台式", 45863, 2022, "Intel", "B", "", "13 代 16 核，中高端全能；功耗偏高", 4324),
    ("酷睿 Ultra 5 245K", "台式", 43506, 2024, "Intel", "B", "", "Arrow Lake 14 核，游戏不如 13600K，能效更好", 4711),
    ("R7-9800X3D", "台式", 39993, 2024, "AMD", "B", "", "游戏最强档（Zen5 + 3D 缓存），生产力一般", 4420),
    ("i5-14600K", "台式", 38691, 2023, "Intel", "B", "", "14 代甜点，游戏/生产力均衡；需注意功耗与散热", 4262),
    ("R7-9700X", "台式", 37161, 2024, "AMD", "B", "", "Zen5 8 核，65W 能效好；游戏看 X3D", 4643),
    ("锐龙 AI 9 HX 370", "笔记本", 35171, 2024, "AMD", "B", "", "Zen5 12 核 + 强核显，轻薄本多核强", 3937),
    ("i7-12700K", "台式", 34389, 2021, "Intel", "B", "", "12 代 12 核，二手甜点；DDR4 平台便宜", 4001),
    ("R7-7800X3D", "台式", 34291, 2023, "AMD", "B", "", "游戏神 U，纯游戏首选；多核偏弱", 3760),
    ("酷睿 Ultra 9 285H", "笔记本", 33746, 2025, "Intel", "B", "", "Arrow Lake-H 轻薄本旗舰，受 45W 功耗限制", 4421),
    ("i7-13700HX", "笔记本", 32575, 2023, "Intel", "B", "", "笔记本 16 核，接近台式 13700 的 80%", 3795),
    ("酷睿 Ultra 7 255H", "笔记本", 30520, 2025, "Intel", "B", "", "轻薄本 16 核，长时间负载掉频明显", 4306),
    ("R5-9600X", "台式", 30007, 2024, "AMD", "B", "", "Zen5 6 核，游戏性价比高", 4569),
    ("锐龙 AI 9 365", "笔记本", 29567, 2024, "AMD", "B", "", "Zen5 10 核轻薄本，多核优于 U 系列", 3861),
    ("R7-5800X3D", "台式", 28304, 2022, "AMD", "B", "", "AM4 末代游戏神 U，老平台升级首选", 3235),
    ("R5-7600", "台式", 27040, 2023, "AMD", "B", "", "Zen4 6 核入门，AM5 起步选择", 3907),
    ("R5-7500F", "台式", 26828, 2023, "AMD", "B", "", "无核显版 7600，性价比高，需独显", 3823),
    ("R7-5700X3D", "台式", 26312, 2024, "AMD", "B", "", "AM4 游戏升级件，性价比高", 2969),
    ("i5-14400F", "台式", 25760, 2024, "Intel", "B", "", "14 代 10 核入门，配中端显卡不瓶颈", 3700),
    ("i7-12700H", "笔记本", 25575, 2022, "Intel", "B", "", "笔记本 12 代 14 核，主流游戏本主力", 3476),
    ("至强 E5-2699 v4", "台式", 25039, 2016, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1958),
    ("i7-13620H", "笔记本", 24152, 2023, "Intel", "B", "", "笔记本 13 代 10 核，性价比游戏本常见", 3544),
    ("i5-13400", "台式", 23734, 2023, "Intel", "B", "", "13 代 10 核，办公 + 轻度游戏够用", 3590),
    ("R7-6800H", "笔记本", 23043, 2022, "AMD", "B", "", "笔记本 Zen3+，核显可低画质游戏", 3174),
    ("至强 E5-2698 v4", "台式", 22837, 2016, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2060),
    ("R7-3700X", "台式", 22453, 2019, "AMD", "B", "", "Zen2 八核，AM4 平台常青", 2654),
    ("R5-5600", "台式", 21541, 2022, "AMD", "B", "", "AM4 甜点，二手整机常见", 3254),
    ("至强 W-2155", "台式", 21063, 2017, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2568),
    ("R7-5800H", "笔记本", 20772, 2021, "AMD", "B", "", "笔记本 Zen3 8 核，上一代主流", 2981),
    ("i7-11800H", "笔记本", 19989, 2021, "Intel", "B", "", "笔记本 11 代 8 核，功耗高、发热大", 3001),
    ("酷睿 Ultra 9 288V", "笔记本", 19720, 2024, "Intel", "B", "", "Lunar Lake 旗舰，能效极好但多核一般", 4262),
    ("至强 E5-2690 v4", "台式", 19307, 2016, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2066),
    ("酷睿 Ultra 7 258V", "笔记本", 19145, 2024, "Intel", "B", "", "Lunar Lake 轻薄本，续航优先", 4008),
    ("i5-12400", "台式", 18749, 2022, "Intel", "B", "", "12 代 6 核，办公主力；带核显可无独显", 3466),
    ("至强 E5-2697 v3", "台式", 18185, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1967),
    ("至强 W-2145", "台式", 17997, 2017, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2583),
    ("至强 E5-2683 v4", "台式", 17591, 2016, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1697),
    ("至强 E-2288G", "台式", 17446, 2019, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2893),
    ("至强 E5-2680 v4", "台式", 17372, 2016, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1929),
    ("至强 E5-2660 v4", "台式", 15687, 2016, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1776),
    ("至强 E5-2680 v3", "台式", 14909, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1794),
    ("锐龙 7 1700", "台式", 14798, 2017, "AMD", "B", "早年", "Zen 八核十六线程", 1996),
    ("i7-10875H", "笔记本", 14618, 2020, "Intel", "B", "", "笔记本 10 代 8 核，老游戏本", 2677),
    ("i7-9700K", "台式", 14409, 2018, "Intel", "B", "", "8 核 8 线程，无超线程", 2855),
    ("至强 E-2176G", "台式", 13580, 2018, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2705),
    ("i7-8700K", "台式", 13577, 2017, "Intel", "B", "早年", "6 核 12 线程", 2712),
    ("至强 E5-2670 v3", "台式", 13497, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1687),
    ("至强 E5-2650 v4", "台式", 13316, 2016, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1678),
    ("锐龙 5 2600", "台式", 13158, 2018, "AMD", "B", "早年", "Zen+ 六核", 2232),
    ("至强 E5-2660 v3", "台式", 13064, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1804),
    ("R5-5500U", "笔记本", 12822, 2021, "AMD", "B", "", "轻薄本 Zen2，多核弱于标压", 2381),
    ("至强 E5-2680 v2", "台式", 12641, 2013, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1776),
    ("至强 E5-2667 v3", "台式", 12523, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2001),
    ("锐龙 5 1600", "台式", 12270, 2017, "AMD", "B", "早年", "Zen 六核十二线程", 2063),
    ("i5-10400F", "台式", 12114, 2020, "Intel", "B", "", "10 代 6 核入门，二手整机便宜", 2541),
    ("至强 E5-2650 v3", "台式", 11701, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1631),
    ("至强 E5-2670 v2", "台式", 11376, 2013, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1608),
    ("至强 E5-2640 v3", "台式", 11042, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1870),
    ("R5-4500U", "笔记本", 10758, 2020, "AMD", "B", "", "轻薄本 Zen2 6 核，办公够用", 2393),
    ("至强 E5-2630 v3", "台式", 10301, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1733),
    ("i7-5820K", "台式", 9816, 2014, "Intel", "B", "早年", "X99 六核十二线程，需 DDR4 四通道", 1992),
    ("i7-8750H", "笔记本", 9793, 2018, "Intel", "B", "", "笔记本 8 代 6 核，老游戏本仍可用", 2261),
    ("i5-9400F", "台式", 9456, 2019, "Intel", "B", "", "6 核 6 线程，无核显", 2420),
    ("至强 E5-2620 v4", "台式", 9295, 2016, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1629),
    ("i5-8400", "台式", 9222, 2017, "Intel", "B", "早年", "6 核 6 线程，办公/轻度游戏常见", 2363),
    ("i7-6700K", "台式", 8925, 2015, "Intel", "B", "早年", "6 代旗舰", 2494),
    ("i5-10300H", "笔记本", 8257, 2020, "Intel", "B", "", "笔记本 10 代 4 核，入门游戏本", 2517),
    ("i7-4790K", "台式", 8062, 2014, "Intel", "B", "早年", "4 代高频旗舰，二手常见", 2463),
    ("至强 E3-1245 v5", "台式", 8031, 2015, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2231),
    ("至强 E5-2620 v3", "台式", 7770, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1690),
    ("i7-7820HK", "笔记本", 7412, 2017, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 2114),
    ("i5-8300H", "笔记本", 7382, 2018, "Intel", "B", "", "笔记本 8 代 4 核 8 线程，老机器", 2229),
    ("至强 E3-1270 v3", "台式", 7255, 2013, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2190),
    ("i7-4770K", "台式", 7137, 2013, "Intel", "B", "早年", "4 代旗舰", 2160),
    ("至强 E3-1240 v3", "台式", 7020, 2013, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2146),
    ("i7-7700HQ", "笔记本", 6879, 2017, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 2047),
    ("至强 E3-1230 v3", "台式", 6834, 2013, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2076),
    ("i7-6820HQ", "笔记本", 6749, 2015, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 1926),
    ("i7-6700HQ", "笔记本", 6525, 2015, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 1915),
    ("i7-3770K", "台式", 6486, 2012, "Intel", "B", "早年", "3 代旗舰四核八线程", 2077),
    ("i5-6600K", "台式", 6302, 2015, "Intel", "B", "早年", "6 代可超频四核", 2314),
    ("锐龙 3 1200", "台式", 6260, 2017, "AMD", "B", "早年", "Zen 入门四核", 1925),
    ("至强 E3-1230 v2", "台式", 6190, 2012, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1977),
    ("FX-8350", "台式", 6090, 2012, "AMD", "B", "早年", "推土机八核，功耗高", 1580),
    ("i3-8100", "台式", 6084, 2017, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 2184),
    ("至强 E3-1225 v5", "台式", 5948, 2015, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2123),
    ("i5-8250U", "笔记本", 5808, 2017, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 1868),
    ("至强 E3-1220 v5", "台式", 5756, 2015, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2013),
    ("i7-4720HQ", "笔记本", 5731, 2015, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 1853),
    ("i5-4690K", "台式", 5699, 2014, "Intel", "B", "早年", "4 代可超频四核", 2185),
    ("至强 E3-1225 v6", "台式", 5623, 2017, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2153),
    ("i7-2600K", "台式", 5485, 2011, "Intel", "B", "早年", "2 代经典八线程", 1741),
    ("i5-4570", "台式", 5239, 2013, "Intel", "B", "早年", "4 代酷睿四核", 2025),
    ("i5-7300HQ", "笔记本", 5080, 2017, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 1944),
    ("i5-3570K", "台式", 4970, 2012, "Intel", "B", "早年", "3 代酷睿四核", 2044),
    ("i5-4460", "台式", 4913, 2014, "Intel", "B", "早年", "4 代酷睿四核", 1902),
    ("i5-6300HQ", "笔记本", 4686, 2015, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 1782),
    ("i3-7100", "台式", 4310, 2017, "Intel", "B", "早年", "7 代酷睿双核", 2268),
    ("FX-6300", "台式", 4221, 2012, "AMD", "B", "早年", "推土机六核，单核很弱", 1487),
    ("i5-2500K", "台式", 4136, 2011, "Intel", "B", "早年", "2 代经典超频四核", 1696),
    ("i3-6100", "台式", 4120, 2015, "Intel", "B", "早年", "6 代酷睿双核", 2145),
    ("i5-2400", "台式", 3873, 2011, "Intel", "B", "早年", "2 代酷睿四核", 1567),
    ("奔腾 G5400", "台式", 3800, 2018, "Intel", "C", "", "6idc/PassMark 未收录，按相邻档位换算估算", 2179),
    ("奔腾 G4560", "台式", 3538, 2017, "Intel", "B", "早年", "双核四线程，当年性价比神 U", 2071),
    ("A10-7870K", "台式", 3501, 2015, "AMD", "B", "早年", "APU 四核，核显占优", 1536),
    ("i5-7200U", "笔记本", 3369, 2016, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 1728),
    ("i3-4130", "台式", 3332, 2013, "Intel", "B", "早年", "4 代酷睿双核", 1872),
    ("i7-920", "台式", 2862, 2008, "Intel", "B", "早年", "1 代酷睿四核八线程（Nehalem），三通道内存", 1214),
    ("i5-750", "台式", 2541, 2009, "Intel", "B", "早年", "1 代酷睿四核（Lynnfield），无超线程", 1221),
    ("i3-3220", "台式", 2276, 2012, "Intel", "B", "早年", "3 代酷睿双核", 1711),
    ("速龙 II X4 640", "台式", 2269, 2010, "AMD", "B", "早年", "AM3 平台四核，仅作量级参考", 1214),
    ("i3-2100", "台式", 1856, 2011, "Intel", "B", "早年", "2 代酷睿双核", 1410),
    ("赛扬 G1840", "台式", 1780, 2014, "Intel", "B", "早年", "入门双核，仅作量级参考", 1582),
    ("i3-530", "台式", 1512, 2010, "Intel", "B", "早年", "1 代酷睿双核，仅作量级参考", 1166),
]


# AI 算力卡：[型号, 类别, BF16 算力, 显存GB, 带宽GB/s, 年份, 厂商, 可信度, 备注]
# 由 tools/sync_data.py 从 data/hardware.json 生成，请勿手工改动此列表
AI = [
    ("Tesla V100 32G SXM2", "数据中心", 125, 32, 900, 2017, "NVIDIA", "B", "Volta；FP16 张量密集，无 BF16"),
    ("A100 40G SXM", "数据中心", 312, 40, 1555, 2020, "NVIDIA", "A", "Ampere；BF16 密集算力"),
    ("A100 80G SXM", "数据中心", 312, 80, 2039, 2020, "NVIDIA", "A", "Ampere 大显存版"),
    ("A800 80G", "特供", 312, 80, 2039, 2021, "NVIDIA", "B", "中国特供：算力同 A100 80G，NVLink 600→400GB/s"),
    ("H100 PCIe", "数据中心", 756, 80, 2039, 2022, "NVIDIA", "A", "PCIe 版，算力约 SXM 的 76%"),
    ("H100 SXM5", "数据中心", 989, 80, 3350, 2022, "NVIDIA", "A", "Hopper 旗舰，NVLink 900GB/s"),
    ("H800 SXM", "特供", 989, 80, 3350, 2023, "NVIDIA", "B", "中国特供：算力同 H100 SXM，NVLink 砍到 400GB/s"),
    ("H200 SXM", "数据中心", 989, 141, 4800, 2024, "NVIDIA", "A", "HBM3e，141GB/4.8TB/s"),
    ("H20", "特供", 148, 96, 4000, 2024, "NVIDIA", "B", "中国特供：算力仅约 H100 SXM 的 15%，但 96GB/4TB/s 适合大模型推理"),
    ("B200 SXM", "数据中心", 2250, 192, 8000, 2024, "NVIDIA", "B", "Blackwell；BF16 密集约 2.25 PFLOPS"),
    ("L4", "数据中心", 121, 24, 300, 2023, "NVIDIA", "A", "72W 低功耗推理卡"),
    ("L40S", "数据中心", 366, 48, 864, 2023, "NVIDIA", "A", "无 NVLink，推理+图形两用"),
    ("RTX A4000", "工作站", 153, 16, 448, 2021, "NVIDIA", "B", "Ampere 单槽工作站卡"),
    ("RTX A5000", "工作站", 222, 24, 768, 2021, "NVIDIA", "B", "Ampere 24G"),
    ("RTX A6000", "工作站", 310, 48, 768, 2020, "NVIDIA", "B", "二手 48G 工作站卡，本地跑模型常见"),
    ("RTX 6000 Ada", "工作站", 363, 48, 960, 2022, "NVIDIA", "B", "Ada 48G，FP16 张量密集"),
    ("RTX PRO 6000 Blackwell", "工作站", 2000, 96, 1792, 2025, "NVIDIA", "C", "96GB 工作站旗舰；密集算力官方未单列，取估值"),
    ("RTX 5090", "消费卡", 419, 32, 1792, 2025, "NVIDIA", "B", "非专业卡，单卡本地跑模型常用；列此便于与专业卡对比"),
    ("RTX 5090D", "特供", 297, 32, 1792, 2025, "NVIDIA", "B", "中国特供：BF16 419→297 TFLOPS，显存仍 32GB"),
    ("RTX 5090D V2", "特供", 297, 24, 1344, 2025, "NVIDIA", "C", "中国特供：显存降到 24GB、带宽 1344GB/s，AI 能力进一步受限"),
    ("Radeon Instinct MI210", "数据中心", 181, 64, 1638, 2022, "AMD", "B", "AMD CDNA2，ROCm 生态"),
    ("MI300X", "数据中心", 1300, 192, 5300, 2023, "AMD", "B", "192GB HBM3，大模型推理显存优势明显"),
    ("Gaudi 3", "数据中心", 1835, 128, 3700, 2024, "Intel", "B", "Habana 架构，非 CUDA 生态"),
    ("昇腾 910B", "数据中心", 376, 64, 1600, 2023, "华为", "C", "国产算力卡（CANN 软件栈）；参数以厂商口径为准，取估值"),
]


SUBHEAD = {
    "gpu": "台式机与笔记本混排在同一条性能标尺上，点两行即可看倍数关系",
    "cpu": "消费级 + 31 款常用至强；跑分＝PassMark CPU Mark 多核吞吐，「单核」列＝PassMark Thread Rating，看游戏与日常响应以单核为准",
    "ai": "按 BF16 密集算力比较，另列显存与带宽；不看 3DMark",
    "src": "跑分从哪来、怎么核对、哪些站的口径不一样——都在这一页，点名字可直接打开",
}


SOURCES = [
    ("天梯排行榜 · CPU", "https://rank.6idc.com/cpu/", "CPU 总跑分 / 单线程 / 核心线程 / TDP，5,389 款", "本表 CPU 分数的主来源。它的总跑分就是 PassMark CPU Mark 口径（抽检与 PassMark 官方逐款相差 0.3% 左右），所以数值可以直接和别的站对比"),
    ("PassMark · cpubenchmark.net", "https://www.cpubenchmark.net/high_end_cpus.html", "CPU Mark 官方库，4,500+ 款", "用来交叉核对 6idc；两源差异超过 8% 的行已在备注里标出官方值"),
    ("PassMark · 单线程榜", "https://www.cpubenchmark.net/singleThread.html", "CPU 单线程评分（Thread Rating），5,400+ 款", "本表「单核」列的口径。总分看多核吞吐、单核看响应速度，两个一起看才不会误判老至强"),
    ("天梯排行榜 · 显卡", "https://rank.6idc.com/gpu/", "显卡 G3D 跑分，2,836 款", "只用来核对排序。本表显卡不用它：G3D 顶级卡会挤成一团（它自己记 5090D 42,306 > 5090 39,521，属样本噪声），老卡又偏宽松"),
    ("3DMark 结果库", "https://www.3dmark.com/", "Time Spy 显卡分", "本表显卡分数的口径，也是显卡性能最常用的公开基准"),
    ("TechPowerUp GPU 数据库", "https://www.techpowerup.com/gpu-specs/", "显存 / 带宽 / 核心数 / TDP 规格", "核对笔记本版、特供版（5090D / 5090D V2 / 4090D）的真实规格"),
    ("Tom's Hardware 显卡层级", "https://www.tomshardware.com/reviews/gpu-hierarchy,4320.html", "跨代相对性能层级", "用于检查跨代排序有没有明显错位"),
    ("NVIDIA / AMD / Intel 官方规格页", "https://www.nvidia.cn/geforce/graphics-cards/", "官方标称算力、显存、功耗", "AI 算力卡与消费卡的 BF16 算力以官方标称的密集算力为准"),
    ("华为昇腾", "https://www.hiascend.com/", "昇腾 910B 等国产算力卡参数", "国产卡缺少统一公开基准，只能按厂商口径取估算值"),
]


def tier_of(kind, score):
    if kind == "gpu":
        if score < 2000:
            return "集显"
        if score < 6000:
            return "入门"
        if score < 10000:
            return "中低"
        if score < 17000:
            return "中端"
        if score < 26000:
            return "中高"
        if score < 40000:
            return "高端"
        return "旗舰"
    if score < 5000:
        return "入门"
    if score < 12000:
        return "中低"
    if score < 22000:
        return "中端"
    if score < 33000:
        return "中高"
    if score < 48000:
        return "高端"
    return "旗舰"


ROW_H = 36
HDR_H = 30


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("%s  v%s" % (APP, VERSION))
        self.geometry("1180x880")
        self.minsize(900, 600)
        self.configure(bg=BG)

        self.tab = "gpu"
        self.flt = "all"
        self.brand = "all"
        self.conf = "all"
        self.sort = "desc"
        self.sel = []

        self.f_name = tkfont.Font(family="Microsoft YaHei UI", size=10, weight="bold")
        self.f_txt = tkfont.Font(family="Microsoft YaHei UI", size=10)
        self.f_sm = tkfont.Font(family="Microsoft YaHei UI", size=9)

        self._build()
        self.refresh()

    # ------------------------------------------------------------ 布局
    def _build(self):
        head = tk.Frame(self, bg=BG)
        head.pack(fill="x", padx=22, pady=(18, 0))
        tk.Label(head, text="硬件性能对照表 · 台式与笔记本同尺对比", bg=BG, fg=INK,
                 font=("Microsoft YaHei UI", 16, "bold")).pack(anchor="w")
        self.sub_lab = tk.Label(head, text=SUBHEAD["gpu"], bg=BG, fg=SUB, font=self.f_sm)
        self.sub_lab.pack(anchor="w", pady=(5, 0))

        tabs = tk.Frame(self, bg="#dfe4ec", padx=4, pady=4)
        tabs.pack(anchor="w", padx=22, pady=(14, 12))
        self.btn_gpu = tk.Button(tabs, text="显卡 GPU", font=self.f_txt, bd=0, relief="flat",
                                 padx=22, pady=7, cursor="hand2",
                                 command=lambda: self.switch_tab("gpu"))
        self.btn_gpu.pack(side="left")
        self.btn_cpu = tk.Button(tabs, text="处理器 CPU", font=self.f_txt, bd=0, relief="flat",
                                 padx=22, pady=7, cursor="hand2",
                                 command=lambda: self.switch_tab("cpu"))
        self.btn_cpu.pack(side="left")
        self.btn_ai = tk.Button(tabs, text="AI 算力卡", font=self.f_txt, bd=0, relief="flat",
                                padx=22, pady=7, cursor="hand2",
                                command=lambda: self.switch_tab("ai"))
        self.btn_ai.pack(side="left")
        self.btn_src = tk.Button(tabs, text="数据来源", font=self.f_txt, bd=0, relief="flat",
                                 padx=22, pady=7, cursor="hand2",
                                 command=lambda: self.switch_tab("src"))
        self.btn_src.pack(side="left")

        bar = tk.Frame(self, bg=BG)
        bar.pack(fill="x", padx=22)
        self.bar1 = bar
        tk.Label(bar, text="搜索", bg=BG, fg=MUT, font=self.f_sm).pack(side="left")
        self.var_q = tk.StringVar()
        wrap = tk.Frame(bar, bg="#cfd8e3")
        wrap.pack(side="left", padx=(6, 14))
        ent = tk.Entry(wrap, textvariable=self.var_q, font=self.f_txt, bd=0, relief="flat",
                       bg="#ffffff", fg=INK, width=24, insertbackground=INK)
        ent.pack(padx=1, pady=1, ipady=5, ipadx=4)
        ent.bind("<KeyRelease>", lambda e: self.refresh())
        self.ent = ent
        self._ph = False
        self._ph_text = "型号关键词，如 1060 / 9070 / Ultra"
        self._ph_on()
        ent.bind("<FocusIn>", self._ph_off)
        ent.bind("<FocusOut>", lambda e: self._ph_on())

        self.chip_holder = tk.Frame(bar, bg=BG)
        self.chip_holder.pack(side="left")
        self.chip_btns = {}
        for key, label in (("all", "全部"), ("台式", "台式"), ("笔记本", "笔记本")):
            b = tk.Button(self.chip_holder, text=label, font=self.f_sm, bd=0, relief="flat",
                          padx=12, pady=6, cursor="hand2",
                          command=lambda k=key: self.set_filter(k))
            b.pack(side="left", padx=3)
            self.chip_btns[key] = b

        self.var_sort = tk.StringVar(value="性能 高→低")
        cb = ttk.Combobox(bar, textvariable=self.var_sort, state="readonly", width=12,
                          values=["性能 高→低", "性能 低→高", "年份 新→旧"])
        cb.pack(side="left", padx=(14, 0))
        cb.bind("<<ComboboxSelected>>", self.on_sort)
        self.sort_cb = cb

        self.lab_count = tk.Label(bar, text="", bg=BG, fg=MUT, font=self.f_sm)
        self.lab_count.pack(side="right")

        # 第二行：厂商筛选
        bar2 = tk.Frame(self, bg=BG)
        bar2.pack(fill="x", padx=22, pady=(8, 0))
        self.bar2 = bar2
        tk.Label(bar2, text="厂商", bg=BG, fg=MUT, font=self.f_sm).pack(side="left")
        self.brand_holder = tk.Frame(bar2, bg=BG)
        self.brand_holder.pack(side="left", padx=(6, 0))
        self.brand_btns = {}
        self._build_brand_chips()

        # 第三行：可信度筛选
        bar3 = tk.Frame(self, bg=BG)
        bar3.pack(fill="x", padx=22, pady=(8, 0))
        self.bar3 = bar3
        tk.Label(bar3, text="可信度", bg=BG, fg=MUT, font=self.f_sm).pack(side="left")
        self.conf_btns = {}
        for key, label in (("all", "全部"), ("A", "A 实测"), ("B", "B 公开平均"), ("C", "C 估算")):
            b = tk.Button(bar3, text=label, font=self.f_sm, bd=0, relief="flat",
                          padx=12, pady=6, cursor="hand2",
                          command=lambda k=key: self.set_conf(k))
            b.pack(side="left", padx=3)
            self.conf_btns[key] = b

        foot = tk.Frame(self, bg=BG)
        foot.pack(side="bottom", fill="x", padx=22, pady=(8, 12))
        self.foot_lab = tk.Label(
            foot, bg=BG, fg=MUT, font=("Microsoft YaHei UI", 8), justify="left",
            anchor="w", wraplength=1040,
            text="跑分：显卡＝3DMark Time Spy 显卡分；CPU＝PassMark CPU Mark 多核（取自天梯排行榜 rank.6idc.com，与 PassMark 官方同口径），"
                 "旁边「单核」列＝PassMark 单线程分（官方 singleThread 榜）；总分只看多核吞吐，老至强总分虚高时请对单核；"
                 "色点＝厂商：绿 NVIDIA / 红 AMD / 蓝 Intel / 灰 华为。\n"
                 "可信度 A ±5% / B ±10–15%（公开基准平均分）/ C ±20–30%（相邻档位换算）；中国特供＝阉割版、老卡·折算＝无 DX12 折算；"
                 "鼠标停在 ⋯ 上可看备注，「数据来源」页有各站链接与口径说明。\n"
                 "AI 分区按 BF16 密集算力 + 显存 + 带宽比，H20 / A800 / H800 / 5090D 系为特供阉割版。")
        self.foot_lab.pack(fill="x")
        foot.bind("<Configure>", lambda e: self.foot_lab.configure(wraplength=max(300, e.width - 6)))

        self.holder = tk.Frame(self, bg=BG)
        self.holder.pack(side="bottom", fill="x")
        self.cmp = tk.Frame(self.holder, bg="#1d2430")
        self.cmp_inner = None

        card = tk.Frame(self, bg=CARD, highlightbackground=LINE, highlightthickness=1)
        card.pack(fill="both", expand=True, padx=22, pady=(12, 0))

        self.hdr = tk.Canvas(card, height=HDR_H, bg="#fbfcfe", highlightthickness=0)
        self.hdr.pack(fill="x")

        body = tk.Frame(card, bg=CARD)
        body.pack(fill="both", expand=True)
        self.cv = tk.Canvas(body, bg=CARD, highlightthickness=0)
        sb = ttk.Scrollbar(body, orient="vertical", command=self.cv.yview)
        self.cv.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.cv.pack(side="left", fill="both", expand=True)

        self.cv.bind("<Button-1>", self.on_click)
        self.cv.bind("<Motion>", self.on_motion)
        self.cv.bind("<Leave>", lambda e: self.hide_tip())
        self.cv.bind("<Configure>", lambda e: self.draw())
        self.hdr.bind("<Configure>", lambda e: self.draw_header())
        self.bind_all("<MouseWheel>", self.on_wheel)

        self._paint_tabs()
        self._paint_chips()
        self._paint_conf()

    def _build_brand_chips(self):
        for b in self.brand_btns.values():
            b.destroy()
        self.brand_btns = {}
        idx = 6 if self.is_ai() else 4
        brands = ["all"] + sorted({r[idx] for r in self.data()})
        for key in brands:
            label = "全部厂商" if key == "all" else key
            b = tk.Button(self.brand_holder, text=label, font=self.f_sm, bd=0, relief="flat",
                          padx=15, pady=6, cursor="hand2",
                          command=lambda k=key: self.set_brand(k))
            b.pack(side="left", padx=3)
            self.brand_btns[key] = b
        self._paint_brands()

    # ------------------------------------------------------------ 占位提示
    def _ph_on(self):
        if not self.var_q.get().strip():
            self._ph = True
            self.ent.configure(fg=MUT)
            self.var_q.set(self._ph_text)
        else:
            self._ph = False

    def _ph_off(self, e=None):
        if self._ph:
            self._ph = False
            self.var_q.set("")
            self.ent.configure(fg=INK)
        else:
            self.ent.configure(fg=INK)

    # ------------------------------------------------------------ 状态
    def switch_tab(self, t):
        self.tab = t
        self.sel = []
        if t == "src":
            for b in (self.bar1, self.bar2, self.bar3):
                b.pack_forget()
            self.sub_lab.configure(text=SUBHEAD["src"])
            self._paint_tabs()
            self.refresh()
            return
        if not self.bar1.winfo_ismapped():
            self.bar1.pack(fill="x", padx=22, before=self.holder)
            self.bar2.pack(fill="x", padx=22, pady=(8, 0), before=self.holder)
            self.bar3.pack(fill="x", padx=22, pady=(8, 0), before=self.holder)
        self.brand = "all"
        self.flt = "all"
        self.conf = "all"
        # 平台（台式 / 笔记本）对 AI 分区无意义，隐藏这一组芯片
        if self.is_ai():
            self.chip_holder.pack_forget()
        else:
            self.chip_holder.pack(side="left", before=self.sort_cb)
        self.sub_lab.configure(text=SUBHEAD.get(t, SUBHEAD["gpu"]))
        self._ph_text = ("型号或类别，如 H100 / 特供" if t == "ai"
                         else "型号、厂商或标签，如 1060 / 常用至强")
        if self._ph:
            self.var_q.set(self._ph_text)
        self._paint_conf()
        self._paint_chips()
        self._build_brand_chips()
        self._paint_tabs()
        self.refresh()

    def set_filter(self, k):
        self.flt = k
        self._paint_chips()
        self.refresh()

    def set_brand(self, k):
        self.brand = k
        self._paint_brands()
        self.refresh()

    def set_conf(self, k):
        self.conf = k
        self._paint_conf()
        self.refresh()

    def _paint_conf(self):
        for k, b in getattr(self, "conf_btns", {}).items():
            if self.conf == k:
                col = "#1d2430" if k == "all" else CONF.get(k, (MUT, ""))[0]
                b.configure(bg=col, fg="#ffffff", activebackground=col,
                            activeforeground="#ffffff")
            else:
                b.configure(bg="#f7f9fc", fg=SUB, activebackground="#eef1f5",
                            activeforeground=INK)

    def on_sort(self, e=None):
        v = self.var_sort.get()
        self.sort = {"性能 高→低": "desc", "性能 低→高": "asc", "年份 新→旧": "year"}[v]
        self.refresh()

    def _paint_tabs(self):
        for b, key in ((self.btn_gpu, "gpu"), (self.btn_cpu, "cpu"),
                       (self.btn_ai, "ai"), (self.btn_src, "src")):
            if self.tab == key:
                b.configure(bg=CARD, fg=INK, activebackground=CARD)
            else:
                b.configure(bg="#dfe4ec", fg=SUB, activebackground="#dfe4ec")

    def _paint_chips(self):
        for k, b in self.chip_btns.items():
            if self.flt == k:
                b.configure(bg="#1d2430", fg="#ffffff", activebackground="#1d2430",
                            activeforeground="#ffffff")
            else:
                b.configure(bg="#f7f9fc", fg=SUB, activebackground="#eef1f5",
                            activeforeground=INK)

    def _paint_brands(self):
        for k, b in getattr(self, "brand_btns", {}).items():
            if self.brand == k:
                col = "#1d2430" if k == "all" else BRAND.get(k, "#1d2430")
                b.configure(bg=col, fg="#ffffff", activebackground=col,
                            activeforeground="#ffffff")
            else:
                b.configure(bg="#f7f9fc", fg=SUB, activebackground="#eef1f5",
                            activeforeground=INK)

    def data(self):
        if self.tab == "gpu":
            return GPU
        if self.tab == "cpu":
            return CPU
        if self.tab == "src":
            return []
        return AI                                  # AI 算力卡

    def is_ai(self):
        return self.tab == "ai"

    def is_src(self):
        return self.tab == "src"

    def rows(self):
        if self.is_src():
            return []
        q = "" if getattr(self, "_ph", False) else self.var_q.get().strip().lower()
        if self.is_ai():
            out = [r for r in AI
                   if (self.brand == "all" or r[6] == self.brand)
                   and (self.conf == "all" or r[7] == self.conf)
                   and (not q or q in r[0].lower() or q in r[1])]
            out.sort(key=lambda r: -r[2])
            return out
        out = [r for r in self.data()
               if (self.flt == "all" or r[1] == self.flt)
               and (self.brand == "all" or r[4] == self.brand)
               and (self.conf == "all" or r[5] == self.conf)
               and (not q or q in r[0].lower() or q in r[4].lower() or q in r[6])]
        if self.sort == "desc":
            out.sort(key=lambda r: -r[2])
        elif self.sort == "asc":
            out.sort(key=lambda r: r[2])
        else:
            out.sort(key=lambda r: (-r[3], -r[2]))
        return out

    def key_of(self, r):
        return "%s|%s|%d" % (self.tab, r[0], r[3])

    def refresh(self):
        self.rows_cache = self.rows()
        self.lab_count.config(text="%d 个来源" % len(SOURCES) if self.is_src()
                              else "%d 款" % len(self.rows_cache))
        self._jump_top = True     # 换分区/筛选/排序后回到列表顶部
        self.draw()
        self.draw_header()
        self.render_cmp()

    # ------------------------------------------------------------ 绘制
    def _cols(self, w):
        x_plat = 250
        x_tag = 310
        x_bar = 402
        x_st = w - 186
        x_tier = w - 176
        x_score = w - 244
        bar_area = max(60, x_score - 50 - x_bar)
        return (x_plat, x_tag, x_bar, bar_area, x_score, x_st, x_tier,
                x_tier + 64, w - 12)

    def draw_header(self):
        c = self.hdr
        c.delete("all")
        w = c.winfo_width()
        if w < 100:
            return
        f = ("Microsoft YaHei UI", 8, "bold")
        if self.is_src():
            c.create_text(22, HDR_H // 2, text="数据来源与口径", anchor="w", fill=MUT, font=f)
            c.create_line(0, HDR_H - 1, w, HDR_H - 1, fill=LINE)
            return
        if self.is_ai():
            c.create_text(22, HDR_H // 2, text="型号", anchor="w", fill=MUT, font=f)
            c.create_text(300, HDR_H // 2, text="类别", anchor="w", fill=MUT, font=f)
            c.create_text(392, HDR_H // 2, text="BF16 算力对比（TFLOPS）", anchor="w", fill=MUT, font=f)
            c.create_text(w - 380, HDR_H // 2, text="算力", anchor="w", fill=MUT, font=f)
            c.create_text(w - 292, HDR_H // 2, text="显存", anchor="w", fill=MUT, font=f)
            c.create_text(w - 194, HDR_H // 2, text="带宽", anchor="w", fill=MUT, font=f)
            c.create_text(w - 116, HDR_H // 2, text="可信", anchor="w", fill=MUT, font=f)
            c.create_text(w - 12, HDR_H // 2, text="年份", anchor="e", fill=MUT, font=f)
            c.create_line(0, HDR_H - 1, w, HDR_H - 1, fill=LINE)
            return
        x_plat, x_tag, x_bar, bar_area, x_score, x_st, x_tier, x_conf, x_year = self._cols(w)
        c.create_text(22, HDR_H // 2, text="型号", anchor="w", fill=MUT, font=f)
        c.create_text(x_plat, HDR_H // 2, text="平台", anchor="w", fill=MUT, font=f)
        c.create_text(x_tag, HDR_H // 2, text="标签", anchor="w", fill=MUT, font=f)
        c.create_text(x_bar, HDR_H // 2, text="跑分对比", anchor="w", fill=MUT, font=f)
        c.create_text(x_score, HDR_H // 2, text="跑分", anchor="e", fill=MUT, font=f)
        if self.tab == "cpu":
            c.create_text(x_st, HDR_H // 2, text="单核", anchor="e", fill=MUT, font=f)
        c.create_text(x_tier, HDR_H // 2, text="档位", anchor="w", fill=MUT, font=f)
        c.create_text(x_conf, HDR_H // 2, text="可信", anchor="w", fill=MUT, font=f)
        c.create_text(x_year, HDR_H // 2, text="年份", anchor="e", fill=MUT, font=f)
        c.create_line(0, HDR_H - 1, w, HDR_H - 1, fill=LINE)

    def draw(self):
        c = self.cv
        c.delete("all")
        self.hide_tip()
        w = c.winfo_width()
        if w < 100:
            return
        if getattr(self, "_jump_top", False):
            self._jump_top = False
            c.yview_moveto(0)
            self.after_idle(lambda: self.cv.yview_moveto(0))
        if self.is_src():
            self.draw_src(w)
            return
        rows = getattr(self, "rows_cache", [])
        total_h = max(len(rows) * ROW_H, 10)
        c.configure(scrollregion=(0, 0, w, total_h))

        if not rows:
            c.create_text(w // 2, 120, text="没有匹配的型号，换个关键词试试",
                          fill=MUT, font=self.f_txt)
            return

        if self.is_ai():
            self.draw_ai(w, rows)
            return

        max_score = max(r[2] for r in self.data())
        x_plat, x_tag, x_bar, bar_area, x_score, x_st, x_tier, x_conf, x_year = self._cols(w)

        for i, r in enumerate(rows):
            name, plat, score, year, brand, conf, tag, note = r[:8]
            st = r[8] if len(r) > 8 else 0
            y0 = i * ROW_H
            y1 = y0 + ROW_H
            mid = y0 + ROW_H // 2
            k = self.key_of(r)
            on = k in self.sel

            if on:
                c.create_rectangle(0, y0, w, y1, fill=SEL, outline="")
            elif i % 2 == 1:
                c.create_rectangle(0, y0, w, y1, fill="#fafbfd", outline="")
            c.create_line(0, y1 - 1, w, y1 - 1, fill="#f0f3f7")

            # 厂商色点
            c.create_oval(14, mid - 4, 22, mid + 4,
                          fill=BRAND.get(brand, MUT), outline="")

            # 型号（超宽截断）
            txt = name
            while self.f_name.measure(txt) > 200 and len(txt) > 4:
                txt = txt[:-2]
            if txt != name:
                txt += "…"
            c.create_text(30, mid, text=txt, anchor="w", fill=INK, font=self.f_name)
            if note:
                c.create_text(x_plat - 6, mid, text="⋯", anchor="e",
                              fill="#9db0c9", font=("Microsoft YaHei UI", 10, "bold"))

            # 平台徽标
            is_dt = plat == "台式"
            bg_c = DT_SOFT if is_dt else NB_SOFT
            fg_c = DT if is_dt else NB
            c.create_rectangle(x_plat, mid - 10, x_plat + 50, mid + 10, fill=bg_c, outline="")
            c.create_text(x_plat + 25, mid, text=plat, fill=fg_c,
                          font=("Microsoft YaHei UI", 8, "bold"))

            # 标签徽标
            if tag:
                tw = self.f_sm.measure(tag) + 12
                c.create_rectangle(x_tag, mid - 9, x_tag + tw, mid + 9,
                                   fill=TAG_COLOR.get(tag, "#8a94a3"), outline="")
                c.create_text(x_tag + tw / 2, mid, text=tag, fill="#ffffff",
                              font=("Microsoft YaHei UI", 8, "bold"))

            # 性能条
            bw = int(bar_area * score / max_score)
            if bw < 3:
                bw = 3
            c.create_rectangle(x_bar, mid - 4, x_bar + bar_area, mid + 4,
                               fill=BAR_TRACK, outline="")
            c.create_rectangle(x_bar, mid - 4, x_bar + bw, mid + 4,
                               fill=BRAND.get(brand, DT) if brand != "Intel" else "#2f8ff0",
                               outline="")
            c.create_text(x_score, mid, text=str(score), anchor="e", fill=SUB,
                          font=("Microsoft YaHei UI", 9, "bold"))
            if st:
                c.create_text(x_st, mid, text=str(st), anchor="e", fill=MUT,
                              font=("Microsoft YaHei UI", 9))

            # 档位
            t = tier_of(self.tab, score)
            c.create_rectangle(x_tier, mid - 9, x_tier + 52, mid + 9,
                               fill=TIER_COLOR.get(t, "#8892a0"), outline="")
            c.create_text(x_tier + 26, mid, text=t, fill="#ffffff",
                          font=("Microsoft YaHei UI", 8, "bold"))

            # 可信度
            ccol = CONF.get(conf, (MUT, ""))[0]
            c.create_rectangle(x_conf, mid - 9, x_conf + 30, mid + 9, fill=ccol, outline="")
            c.create_text(x_conf + 15, mid, text=conf, fill="#ffffff",
                          font=("Microsoft YaHei UI", 8, "bold"))

            c.create_text(x_year, mid, text=str(year), anchor="e", fill=MUT,
                          font=self.f_sm)

    def draw_src(self, w):
        """来源页：每条 = 站名 + 链接 + 拿它干什么 + 口径说明"""
        import webbrowser
        c = self.cv
        wrap_w = max(360, w - 96)
        y = 10
        for i, (name, url, what, note) in enumerate(SOURCES):
            box_h = 88
            c.create_rectangle(8, y, w - 8, y + box_h, fill="#fbfcfe", outline=LINE)
            c.create_text(20, y + 16, text="%d. %s" % (i + 1, name), anchor="w", fill=INK,
                          font=("Microsoft YaHei UI", 10, "bold"))
            c.create_text(20, y + 38, text=url, anchor="w", fill=DT,
                          font=("Microsoft YaHei UI", 9), activefill="#1a4fbf",
                          tags=("src:%d" % i,))
            lines = []
            line = ""
            for ch in note:
                if self.f_sm.measure(line + ch) > wrap_w:
                    lines.append(line)
                    line = ch
                else:
                    line += ch
            if line:
                lines.append(line)
            for j, ln in enumerate(lines[:2]):
                c.create_text(20, y + 56 + j * 17, text=ln, anchor="w", fill=SUB, font=self.f_sm)
            c.create_text(w - 20, y + 16, text=what, anchor="e", fill=MUT, font=self.f_sm)
            y += box_h + 8
        c.configure(scrollregion=(0, 0, w, y + 20))

    def draw_ai(self, w, rows):
        c = self.cv
        max_tf = max(r[2] for r in AI)
        x_bar = 392
        x_score = w - 380
        x_vram = w - 292
        x_bw = w - 194
        x_conf = w - 116
        x_year = w - 12
        bar_area = max(60, x_score - 62 - x_bar)

        for i, r in enumerate(rows):
            name, kind, tf, vram, bw, year, brand, conf, note = r
            y0 = i * ROW_H
            y1 = y0 + ROW_H
            mid = y0 + ROW_H // 2

            if i % 2 == 1:
                c.create_rectangle(0, y0, w, y1, fill="#fafbfd", outline="")
            c.create_line(0, y1 - 1, w, y1 - 1, fill="#f0f3f7")

            c.create_oval(14, mid - 4, 22, mid + 4, fill=BRAND.get(brand, MUT), outline="")

            txt = name
            while self.f_name.measure(txt) > 246 and len(txt) > 4:
                txt = txt[:-2]
            if txt != name:
                txt += "…"
            c.create_text(30, mid, text=txt, anchor="w", fill=INK, font=self.f_name)
            if note:
                c.create_text(300 - 6, mid, text="⋯", anchor="e",
                              fill="#9db0c9", font=("Microsoft YaHei UI", 10, "bold"))

            kw = self.f_sm.measure(kind) + 14
            c.create_rectangle(300, mid - 9, 300 + kw, mid + 9,
                               fill=AI_KIND_COLOR.get(kind, "#8892a0"), outline="")
            c.create_text(300 + kw / 2, mid, text=kind, fill="#ffffff",
                          font=("Microsoft YaHei UI", 8, "bold"))

            bw_px = int(bar_area * tf / max_tf)
            if bw_px < 3:
                bw_px = 3
            c.create_rectangle(x_bar, mid - 4, x_bar + bar_area, mid + 4,
                               fill=BAR_TRACK, outline="")
            c.create_rectangle(x_bar, mid - 4, x_bar + bw_px, mid + 4,
                               fill=BRAND.get(brand, DT), outline="")
            c.create_text(x_score, mid, text="%d" % tf, anchor="w", fill=SUB,
                          font=("Microsoft YaHei UI", 9, "bold"))
            c.create_text(x_vram, mid, text="%dG" % vram, anchor="w", fill=SUB,
                          font=self.f_sm)
            c.create_text(x_bw, mid, text="%d GB/s" % bw, anchor="w", fill=SUB,
                          font=self.f_sm)
            ccol = CONF.get(conf, (MUT, ""))[0]
            c.create_rectangle(x_conf, mid - 9, x_conf + 30, mid + 9, fill=ccol, outline="")
            c.create_text(x_conf + 15, mid, text=conf, fill="#ffffff",
                          font=("Microsoft YaHei UI", 8, "bold"))
            c.create_text(x_year, mid, text=str(year), anchor="e", fill=MUT,
                          font=self.f_sm)

    # ------------------------------------------------------------ 备注气泡
    def on_motion(self, e):
        rows = getattr(self, "rows_cache", [])
        if not rows:
            self.hide_tip()
            return
        idx = int(self.cv.canvasy(e.y)) // ROW_H
        if idx < 0 or idx >= len(rows):
            self.hide_tip()
            return
        note = rows[idx][8] if self.is_ai() else rows[idx][7]
        if not note:
            self.hide_tip()
            return
        self.show_tip(note, e.x_root, e.y_root)

    def show_tip(self, text, x, y):
        if getattr(self, "_tip_text", None) == text and getattr(self, "_tip", None):
            self._tip.geometry("+%d+%d" % (x + 14, y + 18))
            return
        self.hide_tip()
        tip = tk.Toplevel(self)
        tip.overrideredirect(True)
        tip.configure(bg="#1d2430")
        tk.Label(tip, text=text, bg="#1d2430", fg="#e8eef7", justify="left",
                 font=("Microsoft YaHei UI", 9), wraplength=400,
                 padx=11, pady=8).pack()
        tip.geometry("+%d+%d" % (x + 14, y + 18))
        self._tip = tip
        self._tip_text = text

    def hide_tip(self):
        tip = getattr(self, "_tip", None)
        if tip is not None:
            try:
                tip.destroy()
            except Exception:
                pass
        self._tip = None
        self._tip_text = None

    # ------------------------------------------------------------ 交互
    def on_click(self, e):
        import webbrowser
        item = self.cv.find_withtag("current")
        if item:
            tags = self.cv.gettags(item[0])
            for t in tags:
                if t.startswith("src:"):
                    idx = int(t.split(":")[1])
                    webbrowser.open(SOURCES[idx][1])
                    return
        if self.is_ai():
            return
        rows = getattr(self, "rows_cache", [])
        if not rows:
            return
        y = int(self.cv.canvasy(e.y))
        idx = y // ROW_H
        if idx < 0 or idx >= len(rows):
            return
        k = self.key_of(rows[idx])
        if k in self.sel:
            self.sel.remove(k)
        else:
            self.sel.append(k)
            if len(self.sel) > 4:
                self.sel.pop(0)
        self.draw()
        self.render_cmp()

    def on_wheel(self, e):
        try:
            if self.cv.winfo_containing(e.x_root, e.y_root) is self.cv:
                self.cv.yview_scroll(int(-e.delta / 120), "units")
        except Exception:
            pass

    def render_cmp(self):
        if not self.sel:
            self.cmp.pack_forget()
            return
        lookup = {}
        for r in GPU:
            lookup["gpu|%s|%d" % (r[0], r[3])] = r
        for r in CPU:
            lookup["cpu|%s|%d" % (r[0], r[3])] = r
            lookup["xeon|%s|%d" % (r[0], r[3])] = r

        picked = [lookup[k] for k in self.sel if k in lookup]
        if not picked:
            self.cmp.pack_forget()
            return

        if self.cmp_inner:
            self.cmp_inner.destroy()
        box = tk.Frame(self.cmp, bg="#1d2430")
        box.pack(fill="x", padx=18, pady=10)
        self.cmp_inner = box

        tk.Label(box, text="已选对比", bg="#1d2430", fg="#9aa7b8",
                 font=("Microsoft YaHei UI", 8)).pack(side="left", padx=(0, 14))
        base = picked[0][2]
        for i, r in enumerate(picked):
            ratio = "基准" if i == 0 else "%.2f×" % (r[2] / base if base else 0)
            tk.Label(box, text="%s  %s" % (r[0], ratio), bg="#2b3444", fg="#f5c184",
                     font=("Microsoft YaHei UI", 9)).pack(side="left", padx=4, ipady=4, ipadx=8)
        tk.Button(box, text="清空", bd=0, relief="flat", bg="#1d2430", fg="#c2ccda",
                  font=("Microsoft YaHei UI", 8), cursor="hand2",
                  command=self.clear_sel).pack(side="right")
        self.cmp.pack(fill="x")

    def clear_sel(self):
        self.sel = []
        self.cmp.pack_forget()
        self.draw()


if __name__ == "__main__":
    App().mainloop()
