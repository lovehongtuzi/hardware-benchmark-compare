# -*- coding: utf-8 -*-
"""硬件性能对照表 · 桌面版
台式与笔记本同尺对比：显卡 / CPU 两个标签页，支持搜索、平台与厂商筛选、排序、多选倍数对比。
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
VERSION = "1.5"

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

# ---------------------------------------------------------------- 数据
# [型号, 平台, 跑分, 年份, 厂商, 可信度]
# 由 tools/sync_data.py 从 data/hardware.json 生成，请勿手工改动此列表
GPU = [
    ("核显 UHD 620", "笔记本", 400, 2017, "Intel", "B"),
    ("核显 Iris Xe 96EU", "笔记本", 1100, 2020, "Intel", "B"),
    ("核显 Arc 4 核（Ultra 200S）", "笔记本", 1300, 2024, "Intel", "B"),
    ("核显 Arc 130V", "笔记本", 2600, 2024, "Intel", "B"),
    ("核显 Arc 140V", "笔记本", 3300, 2024, "Intel", "B"),
    ("核显 Radeon 760M", "笔记本", 2300, 2023, "AMD", "B"),
    ("核显 Radeon 780M", "笔记本", 3000, 2023, "AMD", "B"),
    ("核显 Radeon 890M", "笔记本", 4000, 2024, "AMD", "B"),
    ("核显 Radeon 8060S（Strix Halo）", "笔记本", 6500, 2025, "AMD", "B"),
    ("GT 1030", "台式", 1500, 2017, "NVIDIA", "B"),
    ("GTX 750 Ti", "台式", 2100, 2014, "NVIDIA", "B"),
    ("GTX 950M", "笔记本", 1900, 2015, "NVIDIA", "B"),
    ("GT 940MX GDDR5", "笔记本", 1500, 2016, "NVIDIA", "B"),
    ("MX150 25W", "笔记本", 1900, 2017, "NVIDIA", "B"),
    ("GTX 960M", "笔记本", 2100, 2015, "NVIDIA", "B"),
    ("GTX 950", "台式", 2600, 2015, "NVIDIA", "B"),
    ("GTX 960 4G", "台式", 3300, 2015, "NVIDIA", "B"),
    ("GTX 1050 笔记本", "笔记本", 3100, 2017, "NVIDIA", "B"),
    ("GTX 1050 2G", "台式", 3700, 2016, "NVIDIA", "B"),
    ("GTX 1050 Ti 笔记本", "笔记本", 3800, 2017, "NVIDIA", "B"),
    ("GTX 1050 Ti 4G", "台式", 4600, 2016, "NVIDIA", "B"),
    ("GTX 1060 3G 笔记本", "笔记本", 4600, 2017, "NVIDIA", "B"),
    ("GTX 1060 3G", "台式", 5100, 2016, "NVIDIA", "B"),
    ("GTX 1060 6G 笔记本", "笔记本", 5000, 2017, "NVIDIA", "B"),
    ("GTX 1060 6G", "台式", 5700, 2016, "NVIDIA", "B"),
    ("GTX 1650 笔记本", "笔记本", 5500, 2019, "NVIDIA", "B"),
    ("GTX 1650", "台式", 6300, 2019, "NVIDIA", "A"),
    ("GTX 1660 Ti 笔记本", "笔记本", 7600, 2019, "NVIDIA", "B"),
    ("GTX 1660", "台式", 7700, 2019, "NVIDIA", "A"),
    ("GTX 1660 Super", "台式", 9000, 2019, "NVIDIA", "A"),
    ("RTX 2060 笔记本", "笔记本", 8300, 2019, "NVIDIA", "B"),
    ("RTX 2060", "台式", 10000, 2019, "NVIDIA", "B"),
    ("RTX 3050 笔记本 95W", "笔记本", 7400, 2021, "NVIDIA", "B"),
    ("RTX 3050 8G", "台式", 9600, 2022, "NVIDIA", "A"),
    ("RTX 3060 笔记本 130W", "笔记本", 9600, 2021, "NVIDIA", "B"),
    ("RTX 3060 12G", "台式", 11300, 2021, "NVIDIA", "A"),
    ("RTX 3060 Ti", "台式", 14500, 2020, "NVIDIA", "A"),
    ("RTX 3070 笔记本", "笔记本", 12500, 2021, "NVIDIA", "B"),
    ("RTX 3070", "台式", 17000, 2020, "NVIDIA", "A"),
    ("RTX 3080 10G", "台式", 21500, 2020, "NVIDIA", "A"),
    ("RTX 3080 20G 魔改", "台式", 21500, 2020, "NVIDIA", "C"),
    ("RTX 3090", "台式", 26000, 2020, "NVIDIA", "A"),
    ("RTX 4060 笔记本 140W", "笔记本", 11500, 2023, "NVIDIA", "B"),
    ("RTX 4060", "台式", 13500, 2023, "NVIDIA", "A"),
    ("RTX 4060 Ti 8G", "台式", 16500, 2023, "NVIDIA", "A"),
    ("RTX 4070 笔记本", "笔记本", 14000, 2023, "NVIDIA", "B"),
    ("RTX 4070", "台式", 22000, 2023, "NVIDIA", "A"),
    ("RTX 4070 Super", "台式", 26500, 2024, "NVIDIA", "A"),
    ("RTX 4070 Ti", "台式", 28500, 2023, "NVIDIA", "A"),
    ("RTX 4080 笔记本", "笔记本", 17500, 2023, "NVIDIA", "B"),
    ("RTX 4080", "台式", 36500, 2022, "NVIDIA", "A"),
    ("RTX 4090 笔记本", "笔记本", 20500, 2023, "NVIDIA", "B"),
    ("RTX 4090", "台式", 46000, 2022, "NVIDIA", "A"),
    ("RTX 5050 笔记本", "笔记本", 9500, 2025, "NVIDIA", "B"),
    ("RTX 5050", "台式", 13000, 2025, "NVIDIA", "A"),
    ("RTX 5060 笔记本", "笔记本", 13000, 2025, "NVIDIA", "B"),
    ("RTX 5060", "台式", 16500, 2025, "NVIDIA", "A"),
    ("RTX 5060 Ti 8G", "台式", 18500, 2025, "NVIDIA", "A"),
    ("RTX 5060 Ti 16G", "台式", 19000, 2025, "NVIDIA", "A"),
    ("RTX 5070 笔记本", "笔记本", 15500, 2025, "NVIDIA", "B"),
    ("RTX 5070", "台式", 26000, 2025, "NVIDIA", "A"),
    ("RTX 5070 Ti 笔记本", "笔记本", 18500, 2025, "NVIDIA", "B"),
    ("RTX 5070 Ti", "台式", 33000, 2025, "NVIDIA", "A"),
    ("RTX 5080 笔记本", "笔记本", 19500, 2025, "NVIDIA", "B"),
    ("RTX 5080", "台式", 40000, 2025, "NVIDIA", "A"),
    ("RTX 5090 笔记本", "笔记本", 25600, 2025, "NVIDIA", "B"),
    ("RTX 5090", "台式", 58000, 2025, "NVIDIA", "A"),
    ("RX 6600", "台式", 10000, 2021, "AMD", "A"),
    ("RX 6650 XT", "台式", 12000, 2022, "AMD", "A"),
    ("RX 6700 XT", "台式", 13500, 2021, "AMD", "A"),
    ("RX 6750 XT", "台式", 14500, 2022, "AMD", "A"),
    ("RX 6800", "台式", 17500, 2020, "AMD", "A"),
    ("RX 6800 XT", "台式", 19500, 2020, "AMD", "A"),
    ("RX 6900 XT", "台式", 21500, 2020, "AMD", "A"),
    ("RX 6950 XT", "台式", 22500, 2022, "AMD", "A"),
    ("RX 7600", "台式", 11000, 2023, "AMD", "A"),
    ("RX 7700 XT", "台式", 16000, 2023, "AMD", "A"),
    ("RX 7800 XT", "台式", 19000, 2023, "AMD", "A"),
    ("RX 7900 GRE", "台式", 21000, 2024, "AMD", "A"),
    ("RX 7900 XT", "台式", 25000, 2022, "AMD", "A"),
    ("RX 7900 XTX", "台式", 29000, 2022, "AMD", "A"),
    ("RX 9060", "台式", 14000, 2025, "AMD", "A"),
    ("RX 9060 XT 16G", "台式", 16000, 2025, "AMD", "A"),
    ("RX 9070 GRE", "台式", 25500, 2025, "AMD", "A"),
    ("RX 9070", "台式", 27500, 2025, "AMD", "A"),
    ("RX 9070 XT", "台式", 30000, 2025, "AMD", "A"),
    ("Arc A380", "台式", 4600, 2022, "Intel", "A"),
    ("Arc A580", "台式", 6500, 2023, "Intel", "A"),
    ("Arc A750", "台式", 7500, 2022, "Intel", "A"),
    ("Arc A770 16G", "台式", 8300, 2022, "Intel", "A"),
    ("Arc B570", "台式", 9000, 2025, "Intel", "A"),
    ("Arc B580", "台式", 10000, 2025, "Intel", "A"),
]

CPU = [
    ("i5-7200U", "笔记本", 1900, 2016, "Intel", "B"),
    ("奔腾 G5400", "台式", 2000, 2018, "Intel", "B"),
    ("至强 E5-2609 v2", "台式", 2600, 2013, "Intel", "B"),
    ("i5-8250U", "笔记本", 2800, 2017, "Intel", "B"),
    ("至强 E3-1220 v2", "台式", 3000, 2012, "Intel", "B"),
    ("i5-6300HQ", "笔记本", 3100, 2015, "Intel", "B"),
    ("至强 E3-1220 v3", "台式", 3100, 2013, "Intel", "B"),
    ("i3-8100", "台式", 3300, 2017, "Intel", "A"),
    ("i5-7300HQ", "笔记本", 3300, 2017, "Intel", "B"),
    ("至强 E5-2609 v3", "台式", 3300, 2014, "Intel", "B"),
    ("i7-4720HQ", "笔记本", 3400, 2015, "Intel", "B"),
    ("至强 E3-1225 v5", "台式", 3400, 2015, "Intel", "B"),
    ("至强 W-2102", "台式", 3400, 2017, "Intel", "B"),
    ("至强 E3-1220 v5", "台式", 3600, 2015, "Intel", "B"),
    ("至强 W-2104", "台式", 3600, 2017, "Intel", "B"),
    ("至强 E-2124", "台式", 3700, 2018, "Intel", "B"),
    ("至强 E3-1220 v6", "台式", 3700, 2017, "Intel", "B"),
    ("至强 E-2224", "台式", 3800, 2019, "Intel", "B"),
    ("至强 E3-1225 v6", "台式", 3900, 2017, "Intel", "B"),
    ("R5-4500U", "笔记本", 4000, 2020, "AMD", "B"),
    ("i7-6700HQ", "笔记本", 4000, 2015, "Intel", "B"),
    ("至强 E-2234", "台式", 4000, 2019, "Intel", "B"),
    ("至强 E5-2623 v3", "台式", 4000, 2014, "Intel", "B"),
    ("至强 E5-2623 v4", "台式", 4000, 2016, "Intel", "B"),
    ("至强 W-2123", "台式", 4000, 2017, "Intel", "B"),
    ("至强 E3-1230 v2", "台式", 4100, 2012, "Intel", "B"),
    ("至强 W-2223", "台式", 4100, 2019, "Intel", "B"),
    ("i7-6820HQ", "笔记本", 4200, 2015, "Intel", "B"),
    ("至强 E3-1240 v2", "台式", 4200, 2012, "Intel", "B"),
    ("至强 E5-2609 v4", "台式", 4200, 2016, "Intel", "B"),
    ("i7-7700HQ", "笔记本", 4300, 2017, "Intel", "B"),
    ("至强 E3-1270 v2", "台式", 4300, 2012, "Intel", "B"),
    ("至强 E3-1230 v3", "台式", 4400, 2013, "Intel", "B"),
    ("至强 E3-1231 v3", "台式", 4400, 2013, "Intel", "B"),
    ("至强 W-2125", "台式", 4400, 2017, "Intel", "B"),
    ("至强 E3-1240 v3", "台式", 4500, 2013, "Intel", "B"),
    ("至强 E3-1245 v3", "台式", 4500, 2013, "Intel", "B"),
    ("至强 E5-2637 v3", "台式", 4500, 2014, "Intel", "B"),
    ("至强 E5-2637 v4", "台式", 4500, 2016, "Intel", "B"),
    ("至强 W-2225", "台式", 4500, 2019, "Intel", "B"),
    ("i5-8300H", "笔记本", 4600, 2018, "Intel", "B"),
    ("至强 E3-1270 v3", "台式", 4600, 2013, "Intel", "B"),
    ("至强 E3-1271 v3", "台式", 4600, 2013, "Intel", "B"),
    ("至强 E3-1275 v3", "台式", 4600, 2013, "Intel", "B"),
    ("至强 E3-1505M v5", "笔记本", 4600, 2015, "Intel", "B"),
    ("至强 E5-1620 v2", "台式", 4600, 2013, "Intel", "B"),
    ("至强 E5-1620 v3", "台式", 4600, 2014, "Intel", "B"),
    ("至强 E5-2620 v2", "台式", 4600, 2013, "Intel", "B"),
    ("至强 Silver 4112", "台式", 4600, 2017, "Intel", "C"),
    ("至强 E-2274G", "台式", 4700, 2019, "Intel", "B"),
    ("至强 E3-1280 v3", "台式", 4700, 2013, "Intel", "B"),
    ("至强 E5-1620 v4", "台式", 4800, 2016, "Intel", "B"),
    ("至强 E5-1630 v3", "台式", 4800, 2014, "Intel", "B"),
    ("至强 E3-1230 v5", "台式", 4900, 2015, "Intel", "B"),
    ("至强 E5-1630 v4", "台式", 4900, 2016, "Intel", "B"),
    ("R5-5500U", "笔记本", 5000, 2021, "AMD", "B"),
    ("i7-7820HK", "笔记本", 5000, 2017, "Intel", "B"),
    ("至强 E3-1240 v5", "台式", 5000, 2015, "Intel", "B"),
    ("至强 E3-1245 v5", "台式", 5000, 2015, "Intel", "B"),
    ("至强 E3-1535M v5", "笔记本", 5000, 2015, "Intel", "B"),
    ("至强 E3-1270 v5", "台式", 5100, 2015, "Intel", "B"),
    ("至强 E3-1275 v5", "台式", 5100, 2015, "Intel", "B"),
    ("至强 E3-1545M v5", "笔记本", 5100, 2015, "Intel", "B"),
    ("至强 E3-1280 v5", "台式", 5200, 2015, "Intel", "B"),
    ("至强 E5-2620 v3", "台式", 5200, 2014, "Intel", "B"),
    ("至强 Gold 5122", "台式", 5200, 2017, "Intel", "C"),
    ("i5-10300H", "笔记本", 5300, 2020, "Intel", "B"),
    ("至强 E3-1230 v6", "台式", 5300, 2017, "Intel", "B"),
    ("至强 E5-2630 v2", "台式", 5300, 2013, "Intel", "B"),
    ("至强 Gold 5222", "台式", 5300, 2019, "Intel", "C"),
    ("至强 E3-1240 v6", "台式", 5400, 2017, "Intel", "B"),
    ("至强 E3-1245 v6", "台式", 5400, 2017, "Intel", "B"),
    ("至强 E3-1270 v6", "台式", 5500, 2017, "Intel", "B"),
    ("至强 E3-1275 v6", "台式", 5500, 2017, "Intel", "B"),
    ("至强 Bronze 3104", "台式", 5600, 2017, "Intel", "C"),
    ("至强 E3-1280 v6", "台式", 5600, 2017, "Intel", "B"),
    ("至强 Bronze 3204", "台式", 5700, 2017, "Intel", "C"),
    ("至强 E-2126G", "台式", 5900, 2018, "Intel", "B"),
    ("至强 E5-2640 v2", "台式", 5900, 2013, "Intel", "B"),
    ("至强 E5-2620 v4", "台式", 6000, 2016, "Intel", "B"),
    ("至强 E-2236", "台式", 6100, 2019, "Intel", "B"),
    ("至强 Silver 4108", "台式", 6300, 2017, "Intel", "C"),
    ("至强 E-2146G", "台式", 6500, 2018, "Intel", "B"),
    ("至强 E-2246G", "台式", 6600, 2019, "Intel", "B"),
    ("至强 E5-1650 v2", "台式", 6600, 2013, "Intel", "B"),
    ("至强 E5-1650 v3", "台式", 6600, 2014, "Intel", "B"),
    ("至强 E5-2643 v3", "台式", 6600, 2014, "Intel", "B"),
    ("至强 E-2136", "台式", 6700, 2018, "Intel", "B"),
    ("至强 E5-2630 v3", "台式", 6700, 2014, "Intel", "B"),
    ("至强 E5-2630 v4", "台式", 6700, 2016, "Intel", "B"),
    ("至强 W-2133", "台式", 6700, 2017, "Intel", "B"),
    ("至强 Bronze 3106", "台式", 6800, 2017, "Intel", "C"),
    ("至强 E5-2643 v4", "台式", 6800, 2016, "Intel", "B"),
    ("至强 E-2176G", "台式", 6900, 2018, "Intel", "B"),
    ("至强 W-2135", "台式", 6900, 2017, "Intel", "B"),
    ("至强 E-2276G", "台式", 7000, 2019, "Intel", "B"),
    ("至强 E5-1660 v2", "台式", 7000, 2013, "Intel", "B"),
    ("至强 W-2235", "台式", 7000, 2019, "Intel", "B"),
    ("至强 E-2186G", "台式", 7100, 2018, "Intel", "B"),
    ("至强 E5-1650 v4", "台式", 7100, 2016, "Intel", "B"),
    ("至强 E5-2650 v2", "台式", 7100, 2013, "Intel", "B"),
    ("至强 E5-2640 v3", "台式", 7200, 2014, "Intel", "B"),
    ("至强 E5-2640 v4", "台式", 7200, 2016, "Intel", "B"),
    ("至强 Silver 4110", "台式", 7200, 2017, "Intel", "C"),
    ("至强 E-2286G", "台式", 7300, 2019, "Intel", "B"),
    ("至强 Silver 4208", "台式", 7400, 2019, "Intel", "C"),
    ("至强 E5-2660 v2", "台式", 7700, 2013, "Intel", "B"),
    ("i7-8750H", "笔记本", 7800, 2018, "Intel", "B"),
    ("至强 E5-2650 v4", "台式", 7800, 2016, "Intel", "B"),
    ("至强 Silver 4114", "台式", 7900, 2017, "Intel", "C"),
    ("i5-10400F", "台式", 8000, 2020, "Intel", "A"),
    ("至强 E5-2650 v3", "台式", 7600, 2014, "Intel", "B"),
    ("至强 Silver 4309Y", "台式", 8000, 2021, "Intel", "C"),
    ("至强 E5-2660 v4", "台式", 8300, 2016, "Intel", "B"),
    ("至强 E5-2670 v2", "台式", 8300, 2013, "Intel", "B"),
    ("至强 Silver 4210", "台式", 8300, 2019, "Intel", "C"),
    ("至强 Silver 4116", "台式", 8400, 2017, "Intel", "C"),
    ("至强 E5-1660 v3", "台式", 8700, 2014, "Intel", "B"),
    ("至强 E5-2660 v3", "台式", 8100, 2014, "Intel", "B"),
    ("至强 E5-2680 v2", "台式", 8800, 2013, "Intel", "B"),
    ("至强 E-2278G", "台式", 8900, 2019, "Intel", "B"),
    ("至强 E5-2667 v3", "台式", 9000, 2014, "Intel", "B"),
    ("至强 Gold 5115", "台式", 9000, 2017, "Intel", "C"),
    ("至强 E5-1680 v3", "台式", 9100, 2014, "Intel", "B"),
    ("至强 E5-2667 v4", "台式", 9100, 2016, "Intel", "B"),
    ("至强 Silver 4214", "台式", 9100, 2019, "Intel", "C"),
    ("至强 W-2145", "台式", 9100, 2017, "Intel", "B"),
    ("至强 E5-2670 v4", "台式", 9200, 2016, "Intel", "B"),
    ("至强 E5-1680 v2", "台式", 9300, 2013, "Intel", "B"),
    ("至强 E5-2670 v3", "台式", 9000, 2014, "Intel", "B"),
    ("至强 E5-2690 v2", "台式", 9300, 2013, "Intel", "B"),
    ("至强 E-2288G", "台式", 9400, 2019, "Intel", "B"),
    ("至强 E5-1660 v4", "台式", 9400, 2016, "Intel", "B"),
    ("i7-10875H", "笔记本", 9500, 2020, "Intel", "B"),
    ("至强 Gold 6134", "台式", 9500, 2017, "Intel", "C"),
    ("至强 E5-2695 v2", "台式", 9600, 2013, "Intel", "B"),
    ("至强 Gold 5215", "台式", 9600, 2019, "Intel", "C"),
    ("至强 Gold 5315Y", "台式", 9600, 2021, "Intel", "C"),
    ("至强 W-2245", "台式", 9600, 2019, "Intel", "B"),
    ("至强 Gold 5217", "台式", 9700, 2019, "Intel", "C"),
    ("至强 W-3223", "台式", 9700, 2019, "Intel", "B"),
    ("至强 E5-2683 v3", "台式", 9800, 2014, "Intel", "B"),
    ("至强 Gold 5120", "台式", 9800, 2017, "Intel", "C"),
    ("至强 E5-2680 v4", "台式", 9900, 2016, "Intel", "B"),
    ("至强 Gold 5118", "台式", 9900, 2017, "Intel", "C"),
    ("至强 E5-2680 v3", "台式", 9700, 2014, "Intel", "B"),
    ("至强 E5-2683 v4", "台式", 10200, 2016, "Intel", "B"),
    ("至强 E5-2697 v2", "台式", 10200, 2013, "Intel", "B"),
    ("至强 E5-2690 v3", "台式", 10400, 2014, "Intel", "B"),
    ("至强 Silver 4310", "台式", 10500, 2021, "Intel", "C"),
    ("至强 Silver 4410Y", "台式", 10500, 2023, "Intel", "C"),
    ("至强 W-2155", "台式", 10600, 2017, "Intel", "B"),
    ("至强 E5-2690 v4", "台式", 10700, 2016, "Intel", "B"),
    ("至强 Gold 6126", "台式", 10700, 2017, "Intel", "C"),
    ("至强 E5-2695 v3", "台式", 10800, 2014, "Intel", "B"),
    ("至强 Silver 4216", "台式", 10900, 2019, "Intel", "C"),
    ("至强 W-2255", "台式", 10900, 2019, "Intel", "B"),
    ("R5-5600", "台式", 11000, 2022, "AMD", "A"),
    ("至强 Silver 4416+", "台式", 11000, 2023, "Intel", "C"),
    ("酷睿 Ultra 7 258V", "笔记本", 11000, 2024, "Intel", "B"),
    ("至强 E5-2695 v4", "台式", 11300, 2016, "Intel", "B"),
    ("至强 Gold 6128", "台式", 11400, 2017, "Intel", "C"),
    ("至强 Platinum 8153", "台式", 11400, 2017, "Intel", "C"),
    ("至强 E5-2697 v3", "台式", 11500, 2014, "Intel", "B"),
    ("至强 Gold 6334", "台式", 11500, 2021, "Intel", "C"),
    ("酷睿 Ultra 9 288V", "笔记本", 11500, 2024, "Intel", "B"),
    ("至强 Gold 5218", "台式", 11600, 2019, "Intel", "C"),
    ("至强 Gold 6132", "台式", 11700, 2017, "Intel", "C"),
    ("至强 E5-2697A v4", "台式", 11800, 2016, "Intel", "B"),
    ("至强 Silver 4215", "台式", 11800, 2019, "Intel", "C"),
    ("至强 E5-2698 v3", "台式", 11900, 2014, "Intel", "B"),
    ("至强 Gold 6130", "台式", 11900, 2017, "Intel", "C"),
    ("R7-5800H", "笔记本", 12000, 2021, "AMD", "B"),
    ("i7-11800H", "笔记本", 12000, 2021, "Intel", "B"),
    ("至强 Silver 4314", "台式", 12000, 2021, "Intel", "C"),
    ("至强 Gold 5220", "台式", 12200, 2019, "Intel", "C"),
    ("至强 W-2175", "台式", 12300, 2017, "Intel", "B"),
    ("至强 E5-2686 v4", "台式", 12400, 2016, "Intel", "B"),
    ("至强 E5-2697 v4", "台式", 12400, 2016, "Intel", "B"),
    ("至强 Gold 6140", "台式", 12400, 2017, "Intel", "C"),
    ("R7-6800H", "笔记本", 12500, 2022, "AMD", "B"),
    ("i5-12400", "台式", 12500, 2022, "Intel", "A"),
    ("至强 Gold 6136", "台式", 12500, 2017, "Intel", "C"),
    ("至强 W-3235", "台式", 12600, 2019, "Intel", "B"),
    ("至强 Gold 6138", "台式", 12700, 2017, "Intel", "C"),
    ("至强 W-2265", "台式", 12800, 2019, "Intel", "B"),
    ("至强 Gold 6142", "台式", 12900, 2017, "Intel", "C"),
    ("至强 E5-2699 v3", "台式", 13000, 2014, "Intel", "B"),
    ("至强 Gold 6230", "台式", 13000, 2019, "Intel", "C"),
    ("至强 Silver 4316", "台式", 13000, 2021, "Intel", "C"),
    ("至强 E5-2698 v4", "台式", 13100, 2016, "Intel", "B"),
    ("至强 Gold 6144", "台式", 13300, 2017, "Intel", "C"),
    ("至强 Gold 6234", "台式", 13400, 2019, "Intel", "C"),
    ("至强 W-3323", "台式", 13400, 2021, "Intel", "C"),
    ("R7-5700X3D", "台式", 13500, 2024, "AMD", "A"),
    ("i7-13620H", "笔记本", 13500, 2023, "Intel", "B"),
    ("至强 Gold 6146", "台式", 13600, 2017, "Intel", "C"),
    ("至强 Gold 6148", "台式", 13700, 2017, "Intel", "C"),
    ("至强 Gold 6238", "台式", 13800, 2019, "Intel", "C"),
    ("R5-7500F", "台式", 14000, 2023, "AMD", "A"),
    ("至强 Gold 6150", "台式", 14000, 2017, "Intel", "C"),
    ("至强 Gold 6240", "台式", 14000, 2019, "Intel", "C"),
    ("至强 W-2195", "台式", 14000, 2017, "Intel", "B"),
    ("至强 Gold 6152", "台式", 14100, 2017, "Intel", "C"),
    ("至强 E5-2699 v4", "台式", 14200, 2016, "Intel", "B"),
    ("至强 Gold 6248", "台式", 14200, 2019, "Intel", "C"),
    ("至强 W-2275", "台式", 14200, 2019, "Intel", "B"),
    ("至强 Gold 6242", "台式", 14300, 2019, "Intel", "C"),
    ("至强 Gold 6154", "台式", 14400, 2017, "Intel", "C"),
    ("R5-7600", "台式", 14500, 2023, "AMD", "A"),
    ("R7-5800X3D", "台式", 14500, 2022, "AMD", "A"),
    ("至强 Gold 6244", "台式", 14500, 2019, "Intel", "C"),
    ("至强 Gold 6246", "台式", 14600, 2019, "Intel", "C"),
    ("至强 Gold 6250", "台式", 14700, 2019, "Intel", "C"),
    ("至强 Gold 6254", "台式", 14800, 2019, "Intel", "C"),
    ("i7-12700H", "笔记本", 15000, 2022, "Intel", "B"),
    ("至强 Gold 5318Y", "台式", 15000, 2021, "Intel", "C"),
    ("至强 Gold 5418Y", "台式", 15000, 2023, "Intel", "C"),
    ("至强 Gold 6252", "台式", 15000, 2019, "Intel", "C"),
    ("至强 Gold 6326", "台式", 15400, 2021, "Intel", "C"),
    ("至强 Gold 5320", "台式", 15800, 2021, "Intel", "C"),
    ("至强 W-3245", "台式", 15800, 2019, "Intel", "B"),
    ("至强 W-3335", "台式", 16300, 2021, "Intel", "C"),
    ("R5-9600X", "台式", 16500, 2024, "AMD", "A"),
    ("至强 Gold 6454", "台式", 16500, 2023, "Intel", "C"),
    ("至强 W-2295", "台式", 16500, 2019, "Intel", "B"),
    ("至强 Gold 6346", "台式", 17000, 2021, "Intel", "C"),
    ("R7-7800X3D", "台式", 17500, 2023, "AMD", "A"),
    ("i5-13400", "台式", 17500, 2023, "Intel", "A"),
    ("至强 Platinum 8168", "台式", 17500, 2017, "Intel", "C"),
    ("酷睿 Ultra 7 255H", "笔记本", 17500, 2025, "Intel", "B"),
    ("至强 Gold 6330", "台式", 17800, 2021, "Intel", "C"),
    ("至强 Gold 6338", "台式", 18500, 2021, "Intel", "C"),
    ("至强 Gold 6444Y", "台式", 18500, 2023, "Intel", "C"),
    ("至强 Platinum 8276", "台式", 18500, 2019, "Intel", "C"),
    ("至强 W-3265", "台式", 18600, 2019, "Intel", "B"),
    ("i5-14400F", "台式", 19000, 2024, "Intel", "A"),
    ("至强 Gold 6342", "台式", 19000, 2021, "Intel", "C"),
    ("至强 Gold 6430", "台式", 19500, 2023, "Intel", "C"),
    ("至强 Platinum 8180", "台式", 19500, 2017, "Intel", "C"),
    ("至强 Gold 6348", "台式", 19800, 2021, "Intel", "C"),
    ("至强 Gold 6442Y", "台式", 19800, 2023, "Intel", "C"),
    ("至强 W-3345", "台式", 19900, 2021, "Intel", "C"),
    ("R7-9800X3D", "台式", 20000, 2024, "AMD", "A"),
    ("至强 Gold 6448Y", "台式", 20000, 2023, "Intel", "C"),
    ("至强 W-3275", "台式", 20000, 2019, "Intel", "B"),
    ("酷睿 Ultra 9 285H", "笔记本", 20000, 2025, "Intel", "B"),
    ("锐龙 AI 9 365", "笔记本", 20000, 2024, "AMD", "B"),
    ("i7-13700HX", "笔记本", 21000, 2023, "Intel", "B"),
    ("至强 Platinum 8280", "台式", 21500, 2019, "Intel", "C"),
    ("至强 Platinum 8352Y", "台式", 21500, 2021, "Intel", "C"),
    ("至强 W5-2455X", "台式", 22000, 2023, "Intel", "C"),
    ("R7-9700X", "台式", 23000, 2024, "AMD", "A"),
    ("至强 Platinum 8360Y", "台式", 23000, 2021, "Intel", "C"),
    ("至强 W-3365", "台式", 23000, 2021, "Intel", "C"),
    ("锐龙 AI 9 HX 370", "笔记本", 23000, 2024, "AMD", "B"),
    ("i5-14600K", "台式", 24000, 2023, "Intel", "A"),
    ("i7-12700K", "台式", 24000, 2021, "Intel", "A"),
    ("至强 Gold 6458Q", "台式", 24000, 2023, "Intel", "C"),
    ("至强 Platinum 8380", "台式", 25000, 2021, "Intel", "C"),
    ("至强 W-3175X", "台式", 25500, 2018, "Intel", "B"),
    ("至强 W-3375", "台式", 25600, 2021, "Intel", "C"),
    ("至强 Platinum 8460Y+", "台式", 26000, 2023, "Intel", "C"),
    ("至强 W7-2475X", "台式", 27000, 2023, "Intel", "C"),
    ("酷睿 Ultra 5 245K", "台式", 28000, 2024, "Intel", "A"),
    ("i7-13700K", "台式", 30000, 2022, "Intel", "A"),
    ("至强 Platinum 8468", "台式", 30000, 2023, "Intel", "C"),
    ("至强 W7-2495X", "台式", 31000, 2023, "Intel", "C"),
    ("酷睿 Ultra 7 255HX", "笔记本", 32000, 2025, "Intel", "B"),
    ("R9-9900X", "台式", 33000, 2024, "AMD", "A"),
    ("至强 Platinum 8480+", "台式", 33000, 2023, "Intel", "C"),
    ("R9-7945HX", "笔记本", 34000, 2023, "AMD", "B"),
    ("酷睿 Ultra 7 265K", "台式", 36000, 2024, "Intel", "A"),
    ("R9-9955HX", "笔记本", 37000, 2025, "AMD", "B"),
    ("R9-7950X", "台式", 38000, 2022, "AMD", "A"),
    ("至强 W9-3495X", "台式", 38000, 2023, "Intel", "C"),
    ("酷睿 Ultra 9 275HX", "笔记本", 38000, 2025, "Intel", "B"),
    ("i9-13900K", "台式", 39000, 2022, "Intel", "A"),
    ("i9-14900K", "台式", 40000, 2023, "Intel", "A"),
    ("酷睿 Ultra 9 285K", "台式", 43000, 2024, "Intel", "A"),
    ("R9-9950X3D", "台式", 44000, 2025, "AMD", "A"),
    ("R9-9950X", "台式", 45000, 2024, "AMD", "A"),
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
    if score < 20000:
        return "中端"
    if score < 30000:
        return "中高"
    if score < 42000:
        return "高端"
    return "旗舰"


ROW_H = 36
HDR_H = 30


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("%s  v%s" % (APP, VERSION))
        self.geometry("1120x800")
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
        tk.Label(head, text="台式机与笔记本混排在同一条性能标尺上，点两行即可看倍数关系",
                 bg=BG, fg=SUB, font=self.f_sm).pack(anchor="w", pady=(5, 0))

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

        bar = tk.Frame(self, bg=BG)
        bar.pack(fill="x", padx=22)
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
        self._ph_on()
        ent.bind("<FocusIn>", self._ph_off)
        ent.bind("<FocusOut>", lambda e: self._ph_on())

        self.chip_btns = {}
        for key, label in (("all", "全部"), ("台式", "台式"), ("笔记本", "笔记本")):
            b = tk.Button(bar, text=label, font=self.f_sm, bd=0, relief="flat",
                          padx=12, pady=6, cursor="hand2",
                          command=lambda k=key: self.set_filter(k))
            b.pack(side="left", padx=3)
            self.chip_btns[key] = b

        self.var_sort = tk.StringVar(value="性能 高→低")
        cb = ttk.Combobox(bar, textvariable=self.var_sort, state="readonly", width=12,
                          values=["性能 高→低", "性能 低→高", "年份 新→旧"])
        cb.pack(side="left", padx=(14, 0))
        cb.bind("<<ComboboxSelected>>", self.on_sort)

        self.lab_count = tk.Label(bar, text="", bg=BG, fg=MUT, font=self.f_sm)
        self.lab_count.pack(side="right")

        # 第二行：厂商筛选
        bar2 = tk.Frame(self, bg=BG)
        bar2.pack(fill="x", padx=22, pady=(8, 0))
        tk.Label(bar2, text="厂商", bg=BG, fg=MUT, font=self.f_sm).pack(side="left")
        self.brand_holder = tk.Frame(bar2, bg=BG)
        self.brand_holder.pack(side="left", padx=(6, 0))
        self.brand_btns = {}
        self._build_brand_chips()

        # 第三行：可信度筛选
        bar3 = tk.Frame(self, bg=BG)
        bar3.pack(fill="x", padx=22, pady=(8, 0))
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
            text="跑分口径：显卡＝3DMark Time Spy 显卡分（Graphics Score），CPU＝Cinebench R23 多核分，取公开平均分近似值；"
                 "受功耗墙与散热影响实际有 ±10% 浮动（笔记本尤其明显），核显跑分随内存频率与功耗设定浮动更大。"
                 "名字前的色点＝厂商：绿 NVIDIA / 红 AMD / 蓝 Intel。\n"
                 "可信度：A＝多份独立评测互证（误差约 ±5%）；B＝公开平均分，样本分散或受功耗/内存配置影响（±10–15%）；"
                 "C＝按核心数×频率外推，公开单路数据稀少（±20–30%，主要是可扩展至强与至强 W 顶级型号）。")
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
        brands = ["all"] + sorted({r[4] for r in self.data()})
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
            self.var_q.set("型号关键词，如 1060 / 9070 / Ultra")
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
        self.brand = "all"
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
        for b, key in ((self.btn_gpu, "gpu"), (self.btn_cpu, "cpu")):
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
        return GPU if self.tab == "gpu" else CPU

    def rows(self):
        q = "" if getattr(self, "_ph", False) else self.var_q.get().strip().lower()
        out = [r for r in self.data()
               if (self.flt == "all" or r[1] == self.flt)
               and (self.brand == "all" or r[4] == self.brand)
               and (self.conf == "all" or r[5] == self.conf)
               and (not q or q in r[0].lower() or q in r[4].lower())]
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
        self.lab_count.config(text="%d 款" % len(self.rows_cache))
        self.cv.yview_moveto(0)   # 换筛选/排序后回到列表顶部，避免停在缩短后的底部
        self.draw()
        self.draw_header()
        self.render_cmp()

    # ------------------------------------------------------------ 绘制
    def _cols(self, w):
        x_plat = 262
        x_bar = 338
        x_tier = max(x_bar + 140, w - 212)
        bar_area = max(70, x_tier - 62 - x_bar)
        return (x_plat, x_bar, bar_area, x_bar + bar_area + 12, x_tier,
                x_tier + 64, w - 12)

    def draw_header(self):
        c = self.hdr
        c.delete("all")
        w = c.winfo_width()
        if w < 100:
            return
        x_plat, x_bar, bar_area, x_score, x_tier, x_conf, x_year = self._cols(w)
        f = ("Microsoft YaHei UI", 8, "bold")
        c.create_text(22, HDR_H // 2, text="型号", anchor="w", fill=MUT, font=f)
        c.create_text(x_plat, HDR_H // 2, text="平台", anchor="w", fill=MUT, font=f)
        c.create_text(x_bar, HDR_H // 2, text="跑分对比", anchor="w", fill=MUT, font=f)
        c.create_text(x_score, HDR_H // 2, text="跑分", anchor="w", fill=MUT, font=f)
        c.create_text(x_tier, HDR_H // 2, text="档位", anchor="w", fill=MUT, font=f)
        c.create_text(x_conf, HDR_H // 2, text="可信", anchor="w", fill=MUT, font=f)
        c.create_text(x_year, HDR_H // 2, text="年份", anchor="e", fill=MUT, font=f)
        c.create_line(0, HDR_H - 1, w, HDR_H - 1, fill=LINE)

    def draw(self):
        c = self.cv
        c.delete("all")
        w = c.winfo_width()
        if w < 100:
            return
        rows = getattr(self, "rows_cache", [])
        total_h = max(len(rows) * ROW_H, 10)
        c.configure(scrollregion=(0, 0, w, total_h))

        if not rows:
            c.create_text(w // 2, 120, text="没有匹配的型号，换个关键词试试",
                          fill=MUT, font=self.f_txt)
            return

        max_score = max(r[2] for r in self.data())
        x_plat, x_bar, bar_area, x_score, x_tier, x_conf, x_year = self._cols(w)

        for i, r in enumerate(rows):
            name, plat, score, year, brand, conf = r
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
            while self.f_name.measure(txt) > 218 and len(txt) > 4:
                txt = txt[:-2]
            if txt != name:
                txt += "…"
            c.create_text(30, mid, text=txt, anchor="w", fill=INK, font=self.f_name)

            # 平台徽标
            is_dt = plat == "台式"
            bg_c = DT_SOFT if is_dt else NB_SOFT
            fg_c = DT if is_dt else NB
            c.create_rectangle(x_plat, mid - 10, x_plat + 50, mid + 10, fill=bg_c, outline="")
            c.create_text(x_plat + 25, mid, text=plat, fill=fg_c,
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
            c.create_text(x_score, mid, text=str(score), anchor="w", fill=SUB,
                          font=("Microsoft YaHei UI", 9, "bold"))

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

    # ------------------------------------------------------------ 交互
    def on_click(self, e):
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
