# -*- coding: utf-8 -*-
"""硬件性能对照表 · 桌面版  v3.3

v3.3（2026-12-30）：显卡分全部只留可验证值——能查到 3DMark Time Spy 原始分的按原始值录入（桌面 55 行 chiptier、
  Intel 10 行与 980 Ti/970/1080 Ti/GT 1030 等 NotebookCheck、笔记本 20 余行 NotebookCheck 均值），查不到的 30 行
  一律标「待定」并把分数留空（显示 待定 N/A），不再做任何折算。
v3.2（2026-12-30）：显卡分全面换实测——桌面 NVIDIA/AMD 55 行改用 chiptier 桌面天梯榜（3DMark Time Spy 显卡分）
  原始值，GTX 980 Ti 用 NotebookCheck 实测 5,058；废弃 v3.0 起的 ×0.76 统一系数（它把 RTX 2060 压到 5,780，
  反而让 GTX 980 Ti 排到 2060 前面）；笔记本行按同口径还原并标注折算；显卡分档阈值随之重设。
v3.1（2026-12-30）：显卡改数据修订——Intel 全部 10 行改用 NotebookCheck 实测（3DMark Time Spy Graphics 均值），核显带样本数；
v3.0（2026-12-30）：
  · CPU 口径改为「单核成绩 + 多核成绩 + 核心数 + 功耗」，并拆成「CPU 单核榜」「CPU 多核榜」两个分区；
  · 显卡口径改为「3DMark 跑分 + 显存 + 带宽 + 功耗」，带宽按 位宽÷8×等效速率 由平台规格算出；
  · 取消 v1.5 起的「可信度 A/B/C」字段与筛选（分数一律取测试平台原始值，不再分级）；
  · 全表按 rank.6idc.com 的当前页面逐条重录，旗舰两行改用 PassMark 官方值。

更早版本：
v2.2 CPU 全表加「单核」列；v2.1 去掉至强分区，只留 31 款常用至强进总榜；
v2.0 四分区（显卡 / 处理器 / 至强 / AI 算力卡），补入早年显卡与早年 CPU、中国特供阉割卡；
v1.5 每行加可信度分级；v1.3 指数改为跑分（显卡 3DMark Time Spy、CPU Cinebench R23）。
"""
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
VERSION = "3.3"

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
    "集显/偏低": "#5b93f5",
    "入门": "#3fae8f",
    "中低": "#d9a13a",
    "中端": "#d4695c",
    "中高": "#8a5cd6",
    "高端": "#a8558f",
    "旗舰": "#c04a8a",
}

TAG_COLOR = {
    "常用至强": "#2f7d5f",
    "中国特供": "#c2703a",
    "老卡": "#7b8698",
    "老卡·折算": "#a0685a",
    "魔改": "#8a5cd6",
    "早年": "#7b8698",
    "核显": "#7b8698",
    "待定": "#9aa4b2",
}

AI_KIND_COLOR = {
    "数据中心": "#2f6fed",
    "工作站": "#8a5cd6",
    "特供": "#c2703a",
    "消费卡": "#7b8698",
}

TIERS = {
    "gpu": [0, 4000, 9000, 15000, 21000, 30000, 36000],
    "cpu_st": [0, 1500, 2300, 3100, 4000, 4500, 4800],
    "cpu_mt": [0, 5000, 10000, 18000, 30000, 45000, 60000],
}
TIER_NAMES = ["集显/偏低", "入门", "中低", "中端", "中高", "高端", "旗舰"]

# ---------------------------------------------------------------- 数据
# 显卡：[型号, 平台, 3DMark分, 显存GB, 带宽GB/s, 功耗W, 年份, 厂商, 标签, 备注]
# CPU ：[型号, 平台, 多核分, 单核分, 核心数, 功耗W, 年份, 厂商, 标签, 备注]
# AI  ：[型号, 类别, BF16算力, 显存GB, 带宽GB/s, 年份, 厂商, 标签, 备注]
# 由 tools/sync_data.py 从 data/hardware.json 生成，请勿手工改动这些列表
GPU = [
    ("RTX 5090", "台式", 49846, 32, 1792, 575, 2025, "NVIDIA", "", ""),
    ("RTX 5090D", "台式", 48733, 32, 1792, 575, 2025, "NVIDIA", "中国特供", "2025-01 中国特供版：AI TOPS 2375（原版 3352），显存仍 32GB/512bit，CUDA 21760 不变；游戏图形分接近原版"),
    ("RTX 5090D V2", "台式", 47786, 24, 1344, 575, 2025, "NVIDIA", "中国特供", "2025-08 起的 D v2：显存 24GB/384bit/1344GB/s（原版 32GB/512bit/1792GB/s），AI TOPS 2375；CUDA 仍 21760，游戏分略降"),
    ("RTX 4090", "台式", 36823, 24, 1008, 450, 2022, "NVIDIA", "", ""),
    ("RTX 4090D", "台式", 34736, 24, 1008, 425, 2024, "NVIDIA", "中国特供", "中国特供：CUDA 14592（原版 16384），AI TOPS 1177（原版 1321），游戏图形分约低 5–8%"),
    ("RTX 5080", "台式", 32281, 16, 960, 360, 2025, "NVIDIA", "", ""),
    ("RTX 4080", "台式", 28225, 16, 717, 320, 2022, "NVIDIA", "", ""),
    ("RTX 5070 Ti", "台式", 27853, 16, 896, 300, 2025, "NVIDIA", "", ""),
    ("RX 9070 XT", "台式", 30683, 16, 645, 304, 2025, "AMD", "", "6idc 排序与本站相反（RX 9070 XT 26,817.0 / RX 7900 XTX 31,241.0），以 Time Spy 为准"),
    ("RX 7900 XTX", "台式", 31222, 24, 960, 355, 2022, "AMD", "", "6idc 排序与本站相反（RX 9070 XT 26,817.0 / RX 7900 XTX 31,241.0），以 Time Spy 为准"),
    ("RTX 4070 Ti", "台式", 23159, 12, 504, 285, 2023, "NVIDIA", "", ""),
    ("RX 9070", "台式", 26765, 16, 645, 220, 2025, "AMD", "", ""),
    ("RTX 4070 Super", "台式", 21452, 12, 504, 220, 2024, "NVIDIA", "", ""),
    ("RTX 3090", "台式", 20277, 24, 936, 350, 2020, "NVIDIA", "", ""),
    ("RTX 5070", "台式", 22387, 12, 672, 250, 2025, "NVIDIA", "", ""),
    ("RTX 5090 笔记本", "笔记本", 23952, 24, 896, 175, 2025, "NVIDIA", "", "3DMark Time Spy Graphics 均值 23952（NotebookCheck 实测库）。"),
    ("RX 9070 GRE", "台式", 22357, 12, 432, 220, 2025, "AMD", "", "6idc 排序与本站相反（RX 9070 GRE 22,714.0 / RX 7900 XT 29,023.0），以 Time Spy 为准"),
    ("RX 7900 XT", "台式", 27981, 20, 800, 300, 2022, "AMD", "", "6idc 排序与本站相反（RX 9070 GRE 22,714.0 / RX 7900 XT 29,023.0），以 Time Spy 为准"),
    ("RX 6950 XT", "台式", 22358, 16, 576, 335, 2022, "AMD", "", ""),
    ("RTX 4070", "台式", 18157, 12, 504, 200, 2023, "NVIDIA", "", ""),
    ("RTX 3080 10G", "台式", 18676, 10, 760, 320, 2020, "NVIDIA", "", ""),
    ("RTX 3080 20G 魔改", "台式", 16340, 10, 760, 320, 2020, "NVIDIA", "魔改", "非公版魔改卡（20GB 显存），按同核心公版水平估值"),
    ("RX 6900 XT", "台式", 18528, 16, 512, 300, 2020, "AMD", "", ""),
    ("RX 7900 GRE", "台式", 21335, 16, 576, 260, 2024, "AMD", "", ""),
    ("RTX 4090 笔记本", "笔记本", 20950, 16, 576, 120, 2023, "NVIDIA", "", "3DMark Time Spy Graphics 均值 20950（NotebookCheck 实测库）。"),
    ("RTX 5080 笔记本", "笔记本", 20727, 16, 896, 130, 2025, "NVIDIA", "", "3DMark Time Spy Graphics 均值 20727（NotebookCheck 实测库）。"),
    ("RX 6800 XT", "台式", 17424, 16, 512, 300, 2020, "AMD", "", ""),
    ("RTX 5060 Ti 16G", "台式", 16253, 16, 448, 180, 2025, "NVIDIA", "", ""),
    ("RX 7800 XT", "台式", 20216, 16, 621, 263, 2023, "AMD", "", ""),
    ("RTX 5060 Ti 8G", "台式", 16146, 8, 448, 180, 2025, "NVIDIA", "", ""),
    ("RTX 5070 Ti 笔记本", "笔记本", 16656, 12, 672, 115, 2025, "NVIDIA", "", "3DMark Time Spy Graphics 均值 16656（NotebookCheck 实测库）。"),
    ("RTX 4080 笔记本", "笔记本", 17764, 12, 432, 110, 2023, "NVIDIA", "", "3DMark Time Spy Graphics 均值 17764（NotebookCheck 实测库）。"),
    ("RX 6800", "台式", 14893, 16, 512, 250, 2020, "AMD", "", ""),
    ("RTX 3070", "台式", 13789, 8, 448, 220, 2020, "NVIDIA", "", ""),
    ("RTX 4060 Ti 8G", "台式", 13595, 8, 288, 160, 2023, "NVIDIA", "", ""),
    ("RTX 5060", "台式", 13853, 8, 448, 145, 2025, "NVIDIA", "", ""),
    ("RX 7700 XT", "台式", 17081, 12, 432, 245, 2023, "AMD", "", ""),
    ("RX 9060 XT 16G", "台式", 16213, 16, 322, 160, 2025, "AMD", "", ""),
    ("RTX 5070 笔记本", "笔记本", 13283, 12, 672, 100, 2025, "NVIDIA", "", "3DMark Time Spy Graphics 均值 13283（NotebookCheck 实测库）。"),
    ("RTX 3060 Ti", "台式", 11751, 8, 448, 200, 2020, "NVIDIA", "", ""),
    ("RX 6750 XT", "台式", 13541, 12, 432, 250, 2022, "AMD", "", ""),
    ("RTX 4070 笔记本", "笔记本", 11609, 8, 256, 115, 2023, "NVIDIA", "", "3DMark Time Spy Graphics 均值 11609（NotebookCheck 实测库）。"),
    ("RX 9060", "台式", 0, 8, 322, 150, 2025, "AMD", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("RTX 4060", "台式", 10644, 8, 288, 115, 2023, "NVIDIA", "", ""),
    ("RX 6700 XT", "台式", 11897, 12, 384, 230, 2021, "AMD", "", ""),
    ("RTX 5050", "台式", 10247, 8, 320, 130, 2025, "NVIDIA", "", ""),
    ("RTX 5060 笔记本", "笔记本", 11674, 8, 448, 130, 2025, "NVIDIA", "", "3DMark Time Spy Graphics 均值 11674（NotebookCheck 实测库）。"),
    ("RTX 3070 笔记本", "笔记本", 0, 8, 448, 115, 2021, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("RX 6650 XT", "台式", 9973, 8, 280, 176, 2022, "AMD", "", ""),
    ("GTX 1080 Ti", "台式", 9372, 11, 968, 250, 2017, "NVIDIA", "", "3DMark Time Spy Graphics 均值 9372（NotebookCheck 实测库）。"),
    ("RTX 4060 笔记本 140W", "笔记本", 9943, 8, 256, 115, 2023, "NVIDIA", "", "3DMark Time Spy Graphics 均值 9943（NotebookCheck 实测库）。"),
    ("RX 5700 XT", "台式", 8850, 8, 448, 225, 2019, "AMD", "老卡", "RDNA1，驱动后期才稳定"),
    ("RTX 3060 12G", "台式", 8972, 12, 360, 170, 2021, "NVIDIA", "", ""),
    ("RX 7600", "台式", 10923, 8, 288, 165, 2023, "AMD", "", ""),
    ("RTX 2060", "台式", 7631, 6, 336, 160, 2019, "NVIDIA", "", ""),
    ("RX 6600", "台式", 8003, 8, 224, 132, 2021, "AMD", "", "3DMark Time Spy Graphics 均值 8003（NotebookCheck 实测库）。"),
    ("Arc B580", "台式", 14650, 12, 456, 190, 2025, "Intel", "", "NotebookCheck 实测 14,650（Time Spy Graphics）"),
    ("RTX 3050 8G", "台式", 6367, 8, 224, 130, 2022, "NVIDIA", "", ""),
    ("RTX 3060 笔记本 130W", "笔记本", 8057, 6, 288, 80, 2021, "NVIDIA", "", "3DMark Time Spy Graphics 均值 8057（NotebookCheck 实测库）。"),
    ("RTX 5050 笔记本", "笔记本", 0, 8, 448, 95, 2025, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("GTX 1080", "台式", 7485, 8, 640, 180, 2016, "NVIDIA", "老卡", ""),
    ("GTX 1660 Super", "台式", 6053, 6, 336, 125, 2019, "NVIDIA", "", ""),
    ("Arc B570", "台式", 12627, 10, 380, 150, 2025, "Intel", "", "NotebookCheck 实测 12,627（Time Spy Graphics）"),
    ("RX Vega 64", "台式", 7044, 8, 968, 295, 2017, "AMD", "", "3DMark Time Spy Graphics 均值 7044（NotebookCheck 实测库）。"),
    ("RTX 2060 笔记本", "笔记本", 6206, 6, 336, 115, 2019, "NVIDIA", "", "3DMark Time Spy Graphics 均值 6206（NotebookCheck 实测库）。"),
    ("Arc A770 16G", "台式", 13850, 16, 512, 225, 2022, "Intel", "", "NotebookCheck 均值 13,849（13,779–13,953，n=3）"),
    ("GTX 1070", "台式", 6383, 8, 256, 150, 2016, "NVIDIA", "老卡", "矿卡重灾区，二手注意"),
    ("GTX 980 Ti", "台式", 5058, 6, 337, 250, 2015, "NVIDIA", "", "3DMark Time Spy Graphics 均值 5058（NotebookCheck 实测库）。"),
    ("RX Vega 56", "台式", 0, 8, 819, 210, 2017, "AMD", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("GTX 1660", "台式", 5449, 6, 192, 120, 2019, "NVIDIA", "", ""),
    ("GTX 1660 Ti 笔记本", "笔记本", 5653, 6, 288, 80, 2019, "NVIDIA", "", "3DMark Time Spy Graphics 均值 5653（NotebookCheck 实测库）。"),
    ("Arc A750", "台式", 12476, 8, 512, 225, 2022, "Intel", "", "NotebookCheck 实测 12,476（Time Spy Graphics）"),
    ("RTX 3050 笔记本 95W", "笔记本", 0, 4, 176, 65, 2021, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("核显 Radeon 8060S（Strix Halo）", "笔记本", 10970, 0, 0, 55, 2025, "AMD", "", "3DMark Time Spy Graphics 均值 10970（NotebookCheck 实测库）。"),
    ("Arc A580", "台式", 10656, 8, 512, 175, 2023, "Intel", "", "NotebookCheck 实测 10,656（Time Spy Graphics）"),
    ("GTX 980", "台式", 0, 4, 224, 165, 2014, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("GTX 1650", "台式", 3699, 4, 51, 75, 2019, "NVIDIA", "", "6idc 排序与本站相反（GTX 1650 7,875.0 / R9 390 8,874.0），以 Time Spy 为准"),
    ("R9 390", "台式", 0, 8, 320, 275, 2015, "AMD", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("GTX 1060 6G", "台式", 4183, 6, 192, 120, 2016, "NVIDIA", "", ""),
    ("RX 580 8G", "台式", 4480, 8, 256, 185, 2017, "AMD", "老卡", "矿卡极多，二手价低"),
    ("GTX 1650 笔记本", "笔记本", 3430, 4, 1024, 50, 2019, "NVIDIA", "", "3DMark Time Spy Graphics 均值 3430（NotebookCheck 实测库）。"),
    ("GTX 970", "台式", 3544, 4, 224, 148, 2014, "NVIDIA", "", "3DMark Time Spy Graphics 均值 3544（NotebookCheck 实测库）。"),
    ("R9 290X", "台式", 4003, 4, 320, 250, 2013, "AMD", "", "3DMark Time Spy Graphics 均值 4003（NotebookCheck 实测库）。"),
    ("RX 480 8G", "台式", 0, 8, 256, 150, 2016, "AMD", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("GTX 1060 3G", "台式", 4183, 3, 192, 120, 2016, "NVIDIA", "", ""),
    ("GTX 1060 6G 笔记本", "笔记本", 3601, 6, 192, 80, 2017, "NVIDIA", "", "3DMark Time Spy Graphics 均值 3601（NotebookCheck 实测库）。"),
    ("GTX 780 Ti", "台式", 0, 3, 336, 250, 2013, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("GTX 1050 Ti 4G", "台式", 2330, 4, 112, 75, 2016, "NVIDIA", "", ""),
    ("GTX 1060 3G 笔记本", "笔记本", 0, 6, 192, 80, 2017, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("Arc A380", "台式", 3915, 6, 186, 75, 2022, "Intel", "", "NotebookCheck 实测 3,915（Sparkle A380 Elf）"),
    ("GTX 780", "台式", 0, 6, 288, 250, 2013, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("核显 Radeon 890M", "笔记本", 3265, 0, 0, 15, 2024, "AMD", "", "3DMark Time Spy Graphics 均值 3265（NotebookCheck 实测库）。"),
    ("GTX 770", "台式", 0, 4, 224, 230, 2013, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("GTX 1050 Ti 笔记本", "笔记本", 0, 4, 112, 75, 2017, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("GTX 1050 2G", "台式", 1820, 2, 112, 75, 2016, "NVIDIA", "", ""),
    ("R9 280X", "台式", 2210, 3, 288, 250, 2013, "AMD", "", "3DMark Time Spy Graphics 中位数 2210（NotebookCheck 实测库，样本少）。"),
    ("HD 7970 GHz", "台式", 0, 3, 288, 250, 2012, "AMD", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("核显 Arc 140V", "笔记本", 3990, 0, 0, 37, 2024, "Intel", "核显", "NotebookCheck 均值 3,992（28W 设定）；分数随内存频率与通道数浮动"),
    ("GTX 960 4G", "台式", 0, 4, 112, 120, 2015, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("GTX 760", "台式", 0, 4, 192, 170, 2013, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("GTX 1050 笔记本", "笔记本", 1672, 4, 112, 75, 2017, "NVIDIA", "", "3DMark Time Spy Graphics 均值 1672（NotebookCheck 实测库）。"),
    ("核显 Radeon 780M", "笔记本", 2659, 0, 0, 15, 2023, "AMD", "", "3DMark Time Spy Graphics 均值 2659（NotebookCheck 实测库）。"),
    ("GTX 680", "台式", 2068, 4, 192, 195, 2012, "NVIDIA", "", "3DMark Time Spy Graphics 中位数 2068（NotebookCheck 实测库，样本少）。"),
    ("GTX 580", "台式", 0, 3, 770, 244, 2010, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("核显 Arc 130V", "笔记本", 2666, 0, 0, 37, 2024, "Intel", "核显", "NotebookCheck 均值 2,666（2,413–2,877，n=4）"),
    ("GTX 950", "台式", 0, 2, 106, 90, 2015, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("GTX 670", "台式", 0, 4, 192, 170, 2012, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("GTX 660 Ti", "台式", 0, 3, 144, 150, 2012, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("GTX 570", "台式", 0, 2, 608, 219, 2010, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("核显 Radeon 760M", "笔记本", 0, 0, 0, 15, 2023, "AMD", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("HD 6970", "台式", 0, 2, 176, 250, 2010, "AMD", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("GTX 750 Ti", "台式", 0, 4, 86, 60, 2014, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
    ("GTX 960M", "笔记本", 1148, 4, 80, 75, 2015, "NVIDIA", "", "3DMark Time Spy Graphics 均值 1148（NotebookCheck 实测库）。"),
    ("GTX 950M", "笔记本", 971, 2, 32, 75, 2015, "NVIDIA", "", "3DMark Time Spy Graphics 中位数 971（NotebookCheck 实测库，样本少）。"),
    ("MX150 25W", "笔记本", 995, 2, 48, 25, 2017, "NVIDIA", "", "3DMark Time Spy Graphics 均值 995（NotebookCheck 实测库）。"),
    ("GT 1030", "台式", 1091, 2, 40, 30, 2017, "NVIDIA", "", "3DMark Time Spy Graphics 均值 1091（NotebookCheck 实测库）。"),
    ("GT 940MX GDDR5", "笔记本", 577, 1, 40, 23, 2016, "NVIDIA", "", "3DMark Time Spy Graphics 均值 577（NotebookCheck 实测库）。"),
    ("核显 Iris Xe 96EU", "笔记本", 1561, 0, 0, 28, 2020, "Intel", "核显", "NotebookCheck 数据库均值 1,561（n=218）"),
    ("核显 UHD 620", "笔记本", 389, 0, 0, 15, 2017, "Intel", "核显", "NotebookCheck 均值 389（299–797，n=88）"),
]
CPU = [
    ("R9-9950X3D", "台式", 70128, 4737, 16, 170, 2025, "AMD", "", "Zen5 双 CCD + 3D V-Cache，游戏与多核双修；功耗高，需好散热"),
    ("酷睿 Ultra 9 285K", "台式", 67230, 5088, 24, 250, 2024, "Intel", "", "Arrow Lake 旗舰，多核退步、能效提升；需 Z890 平台"),
    ("R9-9950X", "台式", 66018, 4736, 16, 170, 2024, "AMD", "", "Zen5 16 核 32 线程，14700K 级多核的换代；AM5 平台"),
    ("R9-7950X", "台式", 62455, 4265, 16, 170, 2022, "AMD", "", "Zen4 16 核，二手性价比高；注意 DDR5 与散热"),
    ("酷睿 Ultra 7 265K", "台式", 58840, 4907, 20, 125, 2024, "Intel", "", "Arrow Lake 20 核，游戏略逊 14 代 i7，能效更好"),
    ("i9-14900K", "台式", 58653, 4696, 24, 125, 2023, "Intel", "", "14 代旗舰，频率高、功耗大；需 360 水冷，注意缩肛风险"),
    ("i9-13900K", "台式", 58562, 4607, 24, 125, 2022, "Intel", "", "13 代旗舰，与 14900K 差距很小，二手更便宜"),
    ("R9-9955HX", "笔记本", 57413, 4445, 16, 55, 2025, "AMD", "", "笔记本 Zen5 16 核，HX 平台功耗墙决定实际成绩"),
    ("酷睿 Ultra 9 275HX", "笔记本", 56436, 4733, 24, 55, 2025, "Intel", "", "笔记本 Arrow Lake-HX 旗舰，受整机功耗限制"),
    ("R9-9900X", "台式", 54635, 4673, 12, 120, 2024, "AMD", "", "Zen5 12 核，游戏略逊 X3D，多核够用"),
    ("R9-7945HX", "笔记本", 54573, 4042, 16, 55, 2023, "AMD", "", "笔记本 Zen4 16 核，接近台式 7900X 的多核"),
    ("酷睿 Ultra 7 255HX", "笔记本", 49325, 4614, 20, 55, 2025, "Intel", "", "笔记本 HX 20 核，长时间负载会掉频"),
    ("i7-13700K", "台式", 45863, 4332, 16, 125, 2022, "Intel", "", "13 代 16 核，中高端全能；功耗偏高"),
    ("酷睿 Ultra 5 245K", "台式", 43506, 4700, 14, 125, 2024, "Intel", "", "Arrow Lake 14 核，游戏不如 13600K，能效更好"),
    ("R7-9800X3D", "台式", 39993, 4429, 8, 120, 2024, "AMD", "", "游戏最强档（Zen5 + 3D 缓存），生产力一般"),
    ("i5-14600K", "台式", 38691, 4272, 14, 125, 2023, "Intel", "", "14 代甜点，游戏/生产力均衡；需注意功耗与散热"),
    ("R7-9700X", "台式", 37161, 4655, 8, 65, 2024, "AMD", "", "Zen5 8 核，65W 能效好；游戏看 X3D"),
    ("锐龙 AI 9 HX 370", "笔记本", 35171, 3974, 12, 28, 2024, "AMD", "", "Zen5 12 核 + 强核显，轻薄本多核强"),
    ("i7-12700K", "台式", 34389, 4012, 12, 190, 2021, "Intel", "", "12 代 12 核，二手甜点；DDR4 平台便宜"),
    ("R7-7800X3D", "台式", 34291, 3759, 8, 120, 2023, "AMD", "", "游戏神 U，纯游戏首选；多核偏弱"),
    ("酷睿 Ultra 9 285H", "笔记本", 33746, 4497, 16, 45, 2025, "Intel", "", "Arrow Lake-H 轻薄本旗舰，受 45W 功耗限制"),
    ("i7-13700HX", "笔记本", 32575, 3817, 16, 55, 2023, "Intel", "", "笔记本 16 核，接近台式 13700 的 80%"),
    ("酷睿 Ultra 7 255H", "笔记本", 30520, 4414, 16, 28, 2025, "Intel", "", "轻薄本 16 核，长时间负载掉频明显"),
    ("R5-9600X", "台式", 30007, 4569, 6, 65, 2024, "AMD", "", "Zen5 6 核，游戏性价比高"),
    ("锐龙 AI 9 365", "笔记本", 29567, 3848, 10, 28, 2024, "AMD", "", "Zen5 10 核轻薄本，多核优于 U 系列"),
    ("R7-5800X3D", "台式", 28304, 3234, 8, 105, 2022, "AMD", "", "AM4 末代游戏神 U，老平台升级首选"),
    ("R5-7600", "台式", 27040, 3909, 6, 65, 2023, "AMD", "", "Zen4 6 核入门，AM5 起步选择"),
    ("R5-7500F", "台式", 26828, 3841, 6, 65, 2023, "AMD", "", "无核显版 7600，性价比高，需独显"),
    ("R7-5700X3D", "台式", 26312, 2969, 8, 105, 2024, "AMD", "", "AM4 游戏升级件，性价比高"),
    ("i5-14400F", "台式", 25760, 3722, 10, 148, 2024, "Intel", "", "14 代 10 核入门，配中端显卡不瓶颈"),
    ("i7-12700H", "笔记本", 25575, 3532, 14, 45, 2022, "Intel", "", "笔记本 12 代 14 核，主流游戏本主力"),
    ("至强 E5-2699 v4", "台式", 25039, 1968, 22, 145, 2016, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("i7-13620H", "笔记本", 24152, 3586, 10, 45, 2023, "Intel", "", "笔记本 13 代 10 核，性价比游戏本常见"),
    ("i5-13400", "台式", 23734, 3541, 10, 154, 2023, "Intel", "", "13 代 10 核，办公 + 轻度游戏够用"),
    ("R7-6800H", "笔记本", 23043, 3209, 8, 45, 2022, "AMD", "", "笔记本 Zen3+，核显可低画质游戏"),
    ("至强 E5-2698 v4", "台式", 22837, 2040, 20, 135, 2016, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("R7-3700X", "台式", 22453, 2656, 8, 65, 2019, "AMD", "", "Zen2 八核，AM4 平台常青"),
    ("R5-5600", "台式", 21541, 3257, 6, 65, 2022, "AMD", "", "AM4 甜点，二手整机常见"),
    ("至强 W-2155", "台式", 21063, 2584, 10, 140, 2017, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("R7-5800H", "笔记本", 20772, 3019, 8, 45, 2021, "AMD", "", "笔记本 Zen3 8 核，上一代主流"),
    ("i7-11800H", "笔记本", 19989, 3042, 8, 45, 2021, "Intel", "", "笔记本 11 代 8 核，功耗高、发热大"),
    ("酷睿 Ultra 9 288V", "笔记本", 19720, 4326, 8, 30, 2024, "Intel", "", "Lunar Lake 旗舰，能效极好但多核一般"),
    ("至强 E5-2690 v4", "台式", 19307, 2072, 14, 135, 2016, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("酷睿 Ultra 7 258V", "笔记本", 19145, 4047, 8, 17, 2024, "Intel", "", "Lunar Lake 轻薄本，续航优先"),
    ("i5-12400", "台式", 18749, 3456, 6, 65, 2022, "Intel", "", "12 代 6 核，办公主力；带核显可无独显"),
    ("至强 E5-2697 v3", "台式", 18185, 1965, 14, 145, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("至强 W-2145", "台式", 17997, 2584, 8, 140, 2017, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("至强 E5-2683 v4", "台式", 17591, 1713, 16, 120, 2016, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("至强 E-2288G", "台式", 17446, 2891, 8, 95, 2019, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("至强 E5-2680 v4", "台式", 17372, 1936, 14, 120, 2016, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("至强 E5-2660 v4", "台式", 15687, 1807, 14, 105, 2016, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("至强 E5-2680 v3", "台式", 14909, 1799, 12, 120, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("锐龙 7 1700", "台式", 14798, 1999, 8, 65, 2017, "AMD", "早年", "Zen 八核十六线程"),
    ("i7-10875H", "笔记本", 14618, 2707, 8, 45, 2020, "Intel", "", "笔记本 10 代 8 核，老游戏本"),
    ("i7-9700K", "台式", 14409, 2864, 8, 95, 2018, "Intel", "", "8 核 8 线程，无超线程"),
    ("至强 E-2176G", "台式", 13580, 2705, 6, 80, 2018, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("i7-8700K", "台式", 13577, 2720, 6, 95, 2017, "Intel", "早年", "6 核 12 线程"),
    ("至强 E5-2670 v3", "台式", 13497, 1690, 12, 120, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("至强 E5-2650 v4", "台式", 13316, 1684, 12, 105, 2016, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("锐龙 5 2600", "台式", 13158, 2239, 6, 65, 2018, "AMD", "早年", "Zen+ 六核"),
    ("至强 E5-2660 v3", "台式", 13064, 1803, 10, 105, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("R5-5500U", "笔记本", 12822, 2417, 6, 15, 2021, "AMD", "", "轻薄本 Zen2，多核弱于标压"),
    ("至强 E5-2680 v2", "台式", 12641, 1789, 10, 115, 2013, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("至强 E5-2667 v3", "台式", 12523, 2007, 8, 135, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("锐龙 5 1600", "台式", 12270, 2065, 6, 65, 2017, "AMD", "早年", "Zen 六核十二线程"),
    ("i5-10400F", "台式", 12114, 2540, 6, 65, 2020, "Intel", "", "10 代 6 核入门，二手整机便宜"),
    ("至强 E5-2650 v3", "台式", 11701, 1639, 10, 105, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("至强 E5-2670 v2", "台式", 11376, 1631, 10, 115, 2013, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("至强 E5-2640 v3", "台式", 11042, 1877, 8, 90, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("R5-4500U", "笔记本", 10758, 2411, 6, 15, 2020, "AMD", "", "轻薄本 Zen2 6 核，办公够用"),
    ("至强 E5-2630 v3", "台式", 10301, 1747, 8, 85, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("i7-5820K", "台式", 9816, 1986, 6, 140, 2014, "Intel", "早年", "X99 六核十二线程，需 DDR4 四通道"),
    ("i7-8750H", "笔记本", 9793, 2275, 6, 45, 2018, "Intel", "", "笔记本 8 代 6 核，老游戏本仍可用"),
    ("i5-9400F", "台式", 9456, 2428, 6, 65, 2019, "Intel", "", "6 核 6 线程，无核显"),
    ("至强 E5-2620 v4", "台式", 9295, 1641, 8, 85, 2016, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("i5-8400", "台式", 9222, 2370, 6, 65, 2017, "Intel", "早年", "6 核 6 线程，办公/轻度游戏常见"),
    ("i7-6700K", "台式", 8925, 2499, 4, 95, 2015, "Intel", "早年", "6 代旗舰"),
    ("i5-10300H", "笔记本", 8257, 2536, 4, 45, 2020, "Intel", "", "笔记本 10 代 4 核，入门游戏本"),
    ("i7-4790K", "台式", 8062, 2466, 4, 88, 2014, "Intel", "早年", "4 代高频旗舰，二手常见"),
    ("至强 E3-1245 v5", "台式", 8031, 2232, 4, 80, 2015, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("至强 E5-2620 v3", "台式", 7770, 1687, 6, 85, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("i7-7820HK", "笔记本", 7412, 2112, 4, 45, 2017, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
    ("i5-8300H", "笔记本", 7382, 2252, 4, 45, 2018, "Intel", "", "笔记本 8 代 4 核 8 线程，老机器"),
    ("至强 E3-1270 v3", "台式", 7255, 2189, 4, 80, 2013, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("i7-4770K", "台式", 7137, 2157, 4, 84, 2013, "Intel", "早年", "4 代旗舰"),
    ("至强 E3-1240 v3", "台式", 7020, 2145, 4, 80, 2013, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("i7-7700HQ", "笔记本", 6879, 2045, 4, 45, 2017, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
    ("至强 E3-1230 v3", "台式", 6834, 2081, 4, 80, 2013, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("i7-6820HQ", "笔记本", 6749, 1931, 4, 45, 2015, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
    ("i7-6700HQ", "笔记本", 6525, 1913, 4, 45, 2015, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
    ("i7-3770K", "台式", 6486, 2072, 4, 77, 2012, "Intel", "早年", "3 代旗舰四核八线程"),
    ("i5-6600K", "台式", 6302, 2315, 4, 91, 2015, "Intel", "早年", "6 代可超频四核"),
    ("锐龙 3 1200", "台式", 6260, 1924, 4, 65, 2017, "AMD", "早年", "Zen 入门四核"),
    ("至强 E3-1230 v2", "台式", 6190, 1983, 4, 69, 2012, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("FX-8350", "台式", 6090, 1582, 8, 125, 2012, "AMD", "早年", "推土机八核，功耗高"),
    ("i3-8100", "台式", 6084, 2202, 4, 65, 2017, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
    ("至强 E3-1225 v5", "台式", 5948, 2104, 4, 80, 2015, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("i5-8250U", "笔记本", 5808, 1883, 4, 15, 2017, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
    ("至强 E3-1220 v5", "台式", 5756, 2055, 4, 80, 2015, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("i7-4720HQ", "笔记本", 5731, 1857, 4, 47, 2015, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
    ("i5-4690K", "台式", 5699, 2194, 4, 88, 2014, "Intel", "早年", "4 代可超频四核"),
    ("至强 E3-1225 v6", "台式", 5623, 2072, 4, 73, 2017, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
    ("i7-2600K", "台式", 5485, 1741, 4, 95, 2011, "Intel", "早年", "2 代经典八线程"),
    ("i5-4570", "台式", 5239, 2033, 4, 84, 2013, "Intel", "早年", "4 代酷睿四核"),
    ("i5-7300HQ", "笔记本", 5080, 1948, 4, 45, 2017, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
    ("i5-3570K", "台式", 4970, 2046, 4, 77, 2012, "Intel", "早年", "3 代酷睿四核"),
    ("i5-4460", "台式", 4913, 1903, 4, 84, 2014, "Intel", "早年", "4 代酷睿四核"),
    ("i5-6300HQ", "笔记本", 4686, 1787, 4, 45, 2015, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
    ("i3-7100", "台式", 4310, 2281, 2, 51, 2017, "Intel", "早年", "7 代酷睿双核"),
    ("FX-6300", "台式", 4221, 1485, 6, 95, 2012, "AMD", "早年", "推土机六核，单核很弱"),
    ("i5-2500K", "台式", 4136, 1698, 4, 95, 2011, "Intel", "早年", "2 代经典超频四核"),
    ("i3-6100", "台式", 4120, 2165, 2, 51, 2015, "Intel", "早年", "6 代酷睿双核"),
    ("i5-2400", "台式", 3873, 1577, 4, 95, 2011, "Intel", "早年", "2 代酷睿四核"),
    ("奔腾 G5400", "台式", 3743, 2193, 2, 54, 2018, "Intel", "", "6idc/PassMark 未收录，按相邻档位换算估算"),
    ("奔腾 G4560", "台式", 3538, 2093, 2, 54, 2017, "Intel", "早年", "双核四线程，当年性价比神 U"),
    ("A10-7870K", "台式", 3501, 1537, 4, 95, 2015, "AMD", "早年", "APU 四核，核显占优"),
    ("i5-7200U", "笔记本", 3369, 1731, 2, 15, 2016, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
    ("i3-4130", "台式", 3332, 1883, 2, 54, 2013, "Intel", "早年", "4 代酷睿双核"),
    ("i7-920", "台式", 2862, 1214, 4, 130, 2008, "Intel", "早年", "1 代酷睿四核八线程（Nehalem），三通道内存"),
    ("i5-750", "台式", 2541, 1226, 4, 95, 2009, "Intel", "早年", "1 代酷睿四核（Lynnfield），无超线程"),
    ("i3-3220", "台式", 2276, 1722, 2, 55, 2012, "Intel", "早年", "3 代酷睿双核"),
    ("速龙 II X4 640", "台式", 2115, 1224, 4, 95, 2010, "AMD", "早年", "AM3 平台四核，仅作量级参考"),
    ("i3-2100", "台式", 1856, 1412, 2, 65, 2011, "Intel", "早年", "2 代酷睿双核"),
    ("赛扬 G1840", "台式", 1780, 1580, 2, 53, 2014, "Intel", "早年", "入门双核，仅作量级参考"),
    ("i3-530", "台式", 1512, 1166, 2, 73, 2010, "Intel", "早年", "1 代酷睿双核，仅作量级参考"),
]
AI = [
    ("Tesla V100 32G SXM2", "数据中心", 125, 32, 900, 2017, "NVIDIA", "", "Volta；FP16 张量密集，无 BF16"),
    ("A100 40G SXM", "数据中心", 312, 40, 1555, 2020, "NVIDIA", "", "Ampere；BF16 密集算力"),
    ("A100 80G SXM", "数据中心", 312, 80, 2039, 2020, "NVIDIA", "", "Ampere 大显存版"),
    ("A800 80G", "特供", 312, 80, 2039, 2021, "NVIDIA", "", "中国特供：算力同 A100 80G，NVLink 600→400GB/s"),
    ("H100 PCIe", "数据中心", 756, 80, 2039, 2022, "NVIDIA", "", "PCIe 版，算力约 SXM 的 76%"),
    ("H100 SXM5", "数据中心", 989, 80, 3350, 2022, "NVIDIA", "", "Hopper 旗舰，NVLink 900GB/s"),
    ("H800 SXM", "特供", 989, 80, 3350, 2023, "NVIDIA", "", "中国特供：算力同 H100 SXM，NVLink 砍到 400GB/s"),
    ("H200 SXM", "数据中心", 989, 141, 4800, 2024, "NVIDIA", "", "HBM3e，141GB/4.8TB/s"),
    ("H20", "特供", 148, 96, 4000, 2024, "NVIDIA", "", "中国特供：算力仅约 H100 SXM 的 15%，但 96GB/4TB/s 适合大模型推理"),
    ("B200 SXM", "数据中心", 2250, 192, 8000, 2024, "NVIDIA", "", "Blackwell；BF16 密集约 2.25 PFLOPS"),
    ("L4", "数据中心", 121, 24, 300, 2023, "NVIDIA", "", "72W 低功耗推理卡"),
    ("L40S", "数据中心", 366, 48, 864, 2023, "NVIDIA", "", "无 NVLink，推理+图形两用"),
    ("RTX A4000", "工作站", 153, 16, 448, 2021, "NVIDIA", "", "Ampere 单槽工作站卡"),
    ("RTX A5000", "工作站", 222, 24, 768, 2021, "NVIDIA", "", "Ampere 24G"),
    ("RTX A6000", "工作站", 310, 48, 768, 2020, "NVIDIA", "", "二手 48G 工作站卡，本地跑模型常见"),
    ("RTX 6000 Ada", "工作站", 363, 48, 960, 2022, "NVIDIA", "", "Ada 48G，FP16 张量密集"),
    ("RTX PRO 6000 Blackwell", "工作站", 2000, 96, 1792, 2025, "NVIDIA", "", "96GB 工作站旗舰；密集算力官方未单列，取估值"),
    ("RTX 5090", "消费卡", 419, 32, 1792, 2025, "NVIDIA", "", "非专业卡，单卡本地跑模型常用；列此便于与专业卡对比"),
    ("RTX 5090D", "特供", 297, 32, 1792, 2025, "NVIDIA", "", "中国特供：BF16 419→297 TFLOPS，显存仍 32GB"),
    ("RTX 5090D V2", "特供", 297, 24, 1344, 2025, "NVIDIA", "", "中国特供：显存降到 24GB、带宽 1344GB/s，AI 能力进一步受限"),
    ("Radeon Instinct MI210", "数据中心", 181, 64, 1638, 2022, "AMD", "", "AMD CDNA2，ROCm 生态"),
    ("MI300X", "数据中心", 1300, 192, 5300, 2023, "AMD", "", "192GB HBM3，大模型推理显存优势明显"),
    ("Gaudi 3", "数据中心", 1835, 128, 3700, 2024, "Intel", "", "Habana 架构，非 CUDA 生态"),
    ("昇腾 910B", "数据中心", 376, 64, 1600, 2023, "华为", "", "国产算力卡（CANN 软件栈）；参数以厂商口径为准，取估值"),
]
SOURCES = [
    ("天梯排行榜 · CPU 榜", "https://rank.6idc.com/cpu/", "多核分 / 单核分 / 核心数 / TDP，5,389 款", "本表 CPU 四列的主来源，全表逐款按该站当前数值录入；它的多核分即 PassMark CPU Mark 口径"),
    ("PassMark 官方 CPU 库", "https://www.cpubenchmark.net/high_end_cpus.html", "CPU Mark 官方值", "交叉核对用。9950X3D、Ultra 9 285K 该站暂无条目，改用官方值 70,128 / 67,230"),
    ("NotebookCheck · GPU 数据库", "https://www.notebookcheck.net/GPU-Benchmarks.100.0.html", "3DMark Time Spy Graphics 实测均值（含样本数与 min/max）", "Intel 显卡全部 10 行按此站实测重录；也是本表唯一能逐款给出样本数的 GPU 实测源"),
    ("PassMark 官方单线程榜", "https://www.cpubenchmark.net/singleThread.html", "CPU 单线程分（Thread Rating）", "单核列口径；与 6idc 单核列互差多在 1% 内，超过 5% 的以官方为准"),
    ("榜单革命 · 桌面显卡天梯榜", "https://www.chiptier.com/gpu/", "3DMark TimeSpy 显卡分（83 款桌面卡，2026-11-09）", "v3.2 起桌面 NVIDIA/AMD 全部 57 行按此站实测重录；此前用 0.76 统一系数换算，已废弃"),
    ("天梯排行榜 · 显卡榜", "https://rank.6idc.com/gpu/", "显存 / 位宽 / 频率 / TDP 规格，2,836 款", "显卡四列规格的来源；其 3DMark Steel Nomad 用于交叉核对本表 Time Spy 排序"),
    ("3DMark 官方结果库", "https://www.3dmark.com/", "Time Spy 显卡分", "本表显卡跑分口径（固定同一测试项，老卡新卡同尺）"),
    ("TechPowerUp GPU 数据库", "https://www.techpowerup.com/gpu-specs/", "官方显存位宽 / 等效速率 / TDP", "带宽按「位宽÷8×等效速率」算，笔记本与特供版逐款用这里校正"),
    ("NVIDIA / AMD / Intel 官方规格", "https://www.nvidia.cn/geforce/graphics-cards/", "官方标称显存、功耗", "5090D / 5090D V2 / 4090D 等特供阉割版按官方规格核对"),
    ("华为昇腾", "https://www.hiascend.com/", "昇腾 910B 等国产卡参数", "国产卡无统一公开基准，按厂商口径取标称值"),
]

SUBHEAD = {
    "gpu": "显卡：3DMark Time Spy 显卡分 + 显存 + 带宽 + 功耗（全表同一测试项，老卡新卡同尺）",
    "cpu_st": "CPU 单核榜：按单核成绩排序（PassMark Thread Rating），附多核成绩、核心数、功耗",
    "cpu_mt": "CPU 多核榜：按多核成绩排序（PassMark CPU Mark），附单核成绩、核心数、功耗",
    "ai": "AI 算力卡：BF16 密集算力 + 显存 + 显存带宽（数据中心卡与消费卡分列标签）",
    "src": "数据来源：每一列取自哪个站、口径是什么、和别家差多少，都写在这里",
}


def tier_of(kind, score):
    th = TIERS[kind]
    idx = 0
    for i, lo in enumerate(th):
        if score >= lo:
            idx = i
    return TIER_NAMES[min(idx, len(TIER_NAMES) - 1)]


ROW_H = 36
HDR_H = 30


class App(tk.Tk):
    def __init__(self, tab="gpu", jump=None):
        super().__init__()
        self.title("%s  v%s" % (APP, VERSION))
        self.geometry("1180x880")
        self.minsize(1024, 640)
        self.configure(bg=BG)

        self.tab = tab
        self.flt = "all"
        self.brand = "all"
        self.sort = "desc"
        self.sel = []
        self.jump = jump

        self.f_name = tkfont.Font(family="Microsoft YaHei UI", size=10, weight="bold")
        self.f_txt = tkfont.Font(family="Microsoft YaHei UI", size=10)
        self.f_sm = tkfont.Font(family="Microsoft YaHei UI", size=9)

        self._build()
        self.switch_tab(tab)

    # ------------------------------------------------------------ 布局
    def _build(self):
        head = tk.Frame(self, bg=BG)
        head.pack(fill="x", padx=22, pady=(18, 0))
        tk.Label(head, text="硬件性能对照表 · 台式与笔记本同尺对比", bg=BG, fg=INK,
                 font=("Microsoft YaHei UI", 16, "bold")).pack(anchor="w")
        self.sub_lab = tk.Label(head, text=SUBHEAD["gpu"], bg=BG, fg=SUB, font=self.f_sm)
        self.sub_lab.pack(anchor="w", pady=(5, 0))

        tabs = tk.Frame(self, bg="#dfe4ec", padx=4, pady=4)
        tabs.pack(anchor="w", padx=22, pady=(14, 10))
        self.tab_btns = {}
        for key, label in (("gpu", "显卡 GPU"), ("cpu_st", "CPU 单核榜"),
                           ("cpu_mt", "CPU 多核榜"), ("ai", "AI 算力卡"),
                           ("src", "数据来源")):
            b = tk.Button(tabs, text=label, font=self.f_txt, bd=0, relief="flat",
                          padx=18, pady=7, cursor="hand2",
                          command=lambda k=key: self.switch_tab(k))
            b.pack(side="left")
            self.tab_btns[key] = b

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
        self._ph_text = "型号关键词，如 1060 / 9070 / E5"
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

        self.var_sort = tk.StringVar(value="成绩 高→低")
        cb = ttk.Combobox(bar, textvariable=self.var_sort, state="readonly", width=12,
                          values=["成绩 高→低", "成绩 低→高", "年份 新→旧", "功耗 低→高"])
        cb.pack(side="left", padx=(14, 0))
        cb.bind("<<ComboboxSelected>>", self.on_sort)
        self.sort_cb = cb

        self.lab_count = tk.Label(bar, text="", bg=BG, fg=MUT, font=self.f_sm)
        self.lab_count.pack(side="right")

        bar2 = tk.Frame(self, bg=BG)
        bar2.pack(fill="x", padx=22, pady=(8, 0))
        self.bar2 = bar2
        tk.Label(bar2, text="厂商", bg=BG, fg=MUT, font=self.f_sm).pack(side="left")
        self.brand_holder = tk.Frame(bar2, bg=BG)
        self.brand_holder.pack(side="left", padx=(6, 0))
        self.brand_btns = {}

        foot = tk.Frame(self, bg=BG)
        foot.pack(side="bottom", fill="x", padx=22, pady=(8, 12))
        self.foot_lab = tk.Label(
            foot, bg=BG, fg=MUT, font=("Microsoft YaHei UI", 8), justify="left",
            anchor="w", wraplength=1040,
            text="口径：显卡跑分＝3DMark Time Spy 显卡分；CPU 多核＝PassMark CPU Mark，单核＝PassMark Thread Rating；"
                 "显卡分只收公开的 3DMark Time Spy 显卡分：桌面 NVIDIA/AMD 取 chiptier 桌面天梯榜原始值，Intel 10 行与 GTX 980 Ti、GTX 970、GTX 1080 Ti、GT 1030、R9 290X 等取 NotebookCheck 实测，笔记本行取 NotebookCheck 同型号多机型均值（备注带样本数）；查不到原始分的行标「待定」、分数留空显示 待定 N/A，不做任何折算。CPU 多核取 PassMark CPU Mark，单核取 PassMark Thread Rating，均按 rank.6idc.com 当前页面录入。\n"
                 "带宽＝显存位宽÷8×等效速率（GDDR6/7 双倍数据率、GDDR6X 四倍、HBM 按平台标称）；"
                 "核显无独立显存，带宽记 0 并显示「—」，备注里说明共享内存的影响。\n"
                 "色点＝厂商：绿 NVIDIA / 红 AMD / 蓝 Intel / 灰 华为；鼠标停在 ⋯ 上看备注，「数据来源」页有全部链接。")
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

    # ------------------------------------------------------------ 状态
    def switch_tab(self, t):
        self.tab = t
        self.sel = []
        if t == "src":
            for b in (self.bar1, self.bar2):
                b.pack_forget()
            self.sub_lab.configure(text=SUBHEAD["src"])
            self._paint_tabs()
            self.refresh()
            return
        if not self.bar1.winfo_ismapped():
            self.bar1.pack(fill="x", padx=22, before=self.holder)
            self.bar2.pack(fill="x", padx=22, pady=(8, 0), before=self.holder)
        self.brand = "all"
        self.flt = "all"
        if self.is_ai():
            self.chip_holder.pack_forget()
        else:
            self.chip_holder.pack(side="left", before=self.sort_cb)
        self._ph_text = ("型号或类别，如 H100 / 特供" if t == "ai"
                         else "型号、厂商或标签，如 1060 / 常用至强")
        if self._ph:
            self.var_q.set(self._ph_text)
        self.sub_lab.configure(text=SUBHEAD.get(t, SUBHEAD["gpu"]))
        self._build_brand_chips()
        self._paint_tabs()
        self._paint_chips()
        self.refresh()

    def set_filter(self, k):
        self.flt = k
        self._paint_chips()
        self.refresh()

    def set_brand(self, k):
        self.brand = k
        self._paint_brands()
        self.refresh()

    def _paint_tabs(self):
        for k, b in self.tab_btns.items():
            if self.tab == k:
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

    def _build_brand_chips(self):
        for b in self.brand_btns.values():
            b.destroy()
        self.brand_btns = {}
        idx = 6 if self.is_ai() else 7
        brands = ["all"] + sorted({r[idx] for r in self.data()})
        for key in brands:
            label = "全部厂商" if key == "all" else key
            b = tk.Button(self.brand_holder, text=label, font=self.f_sm, bd=0, relief="flat",
                          padx=15, pady=6, cursor="hand2",
                          command=lambda k=key: self.set_brand(k))
            b.pack(side="left", padx=3)
            self.brand_btns[key] = b
        self._paint_brands()

    def on_sort(self, e=None):
        v = self.var_sort.get()
        self.sort = {"成绩 高→低": "desc", "成绩 低→高": "asc",
                     "年份 新→旧": "year", "功耗 低→高": "tdp"}[v]
        self.refresh()

    def data(self):
        if self.tab == "gpu":
            return GPU
        if self.tab in ("cpu_st", "cpu_mt"):
            return CPU
        if self.tab == "src":
            return []
        return AI

    def is_ai(self):
        return self.tab == "ai"

    def is_src(self):
        return self.tab == "src"

    def main_idx(self):
        """本榜排序与画条形所用的主指标在行元组里的下标。"""
        if self.tab == "cpu_st":
            return 3
        return 2

    def rows(self):
        if self.is_src():
            return []
        q = "" if getattr(self, "_ph", False) else self.var_q.get().strip().lower()
        mi = self.main_idx()
        if self.is_ai():
            out = [r for r in AI
                   if (self.brand == "all" or r[6] == self.brand)
                   and (not q or q in r[0].lower() or q in r[1] or q in r[7])]
        else:
            out = [r for r in self.data()
                   if (self.flt == "all" or r[1] == self.flt)
                   and (self.brand == "all" or r[7] == self.brand)
                   and (not q or q in r[0].lower() or q in r[7].lower() or q in r[8])]
        if self.sort == "asc":
            out.sort(key=lambda r: r[mi])
        elif self.sort == "year":
            out.sort(key=lambda r: (-r[6], -r[mi]))
        elif self.sort == "tdp" and not self.is_ai():
            out.sort(key=lambda r: (r[5], -r[mi]))
        else:
            out.sort(key=lambda r: -r[mi])
        return out

    def key_of(self, r):
        return "%s|%s" % (self.tab, r[0])

    def refresh(self):
        self.rows_cache = self.rows()
        self.lab_count.config(text="%d 个来源" % len(SOURCES) if self.is_src()
                              else "%d 款" % len(self.rows_cache))
        self._jump_top = True
        self.draw()
        self.draw_header()
        self.render_cmp()
        if self.jump:
            j, self.jump = self.jump, None
            self.after_idle(lambda: self._scroll_to(j))

    def _scroll_to(self, frac):
        rows = getattr(self, "rows_cache", [])
        if not rows:
            return
        self.cv.update_idletasks()
        total = len(rows) * ROW_H
        vis = self.cv.winfo_height()
        y = frac * total - vis / 2.0
        self.cv.yview_moveto(max(0.0, min(1.0, y / total)))

    # ------------------------------------------------------------ 列位置
    def _cols(self, w):
        """右侧各列贴右边排，窗口变宽只影响条形区宽度。"""
        if self.is_ai():
            x_tf = w - 210
            x_bar = 336
            return dict(x_kind=250, x_bar=x_bar, bar_area=max(80, x_tf - 76 - x_bar),
                        x_tf=x_tf, x_vram=w - 132, x_bw=w - 52, x_year=w - 12)
        x_tdp = w - 122
        x_tier = w - 112
        x_year = w - 10
        if self.tab == "gpu":
            x_bw = w - 200
            x_vram = w - 268
            x_score = w - 340
            x_bar = 396
            return dict(x_plat=236, x_tag=292, x_bar=x_bar,
                        bar_area=max(80, x_score - 76 - x_bar), x_score=x_score,
                        x_vram=x_vram, x_bw=x_bw, x_tdp=x_tdp, x_tier=x_tier,
                        x_year=x_year)
        x_cores = w - 188
        x_mt = w - 250
        x_st = w - 312
        x_bar = 396
        return dict(x_plat=236, x_tag=292, x_bar=x_bar,
                    bar_area=max(80, x_st - 78 - x_bar),
                    x_st=x_st, x_mt=x_mt, x_cores=x_cores,
                    x_tdp=x_tdp, x_tier=x_tier, x_year=x_year)

    # ------------------------------------------------------------ 绘制
    def draw_header(self):
        c = self.hdr
        c.delete("all")
        w = c.winfo_width()
        if w < 100:
            return
        f = ("Microsoft YaHei UI", 8, "bold")
        y = HDR_H // 2
        if self.is_src():
            c.create_text(22, y, text="数据来源与口径", anchor="w", fill=MUT, font=f)
            c.create_line(0, HDR_H - 1, w, HDR_H - 1, fill=LINE)
            return
        x = self._cols(w)
        c.create_text(22, y, text="型号", anchor="w", fill=MUT, font=f)
        if self.is_ai():
            c.create_text(x["x_kind"], y, text="类别", anchor="w", fill=MUT, font=f)
            c.create_text(x["x_bar"], y, text="BF16 算力对比（TFLOPS）", anchor="w", fill=MUT, font=f)
            c.create_text(x["x_tf"], y, text="算力", anchor="e", fill=MUT, font=f)
            c.create_text(x["x_vram"], y, text="显存 G", anchor="e", fill=MUT, font=f)
            c.create_text(x["x_bw"], y, text="带宽 GB/s", anchor="e", fill=MUT, font=f)
            c.create_text(x["x_year"], y, text="年份", anchor="e", fill=MUT, font=f)
            c.create_line(0, HDR_H - 1, w, HDR_H - 1, fill=LINE)
            return
        c.create_text(x["x_plat"], y, text="平台", anchor="w", fill=MUT, font=f)
        c.create_text(x["x_tag"], y, text="标签", anchor="w", fill=MUT, font=f)
        if self.tab == "gpu":
            c.create_text(x["x_bar"], y, text="3DMark 显卡分对比", anchor="w", fill=MUT, font=f)
            c.create_text(x["x_score"], y, text="跑分", anchor="e", fill=MUT, font=f)
            c.create_text(x["x_vram"], y, text="显存 G", anchor="e", fill=MUT, font=f)
            c.create_text(x["x_bw"], y, text="带宽 GB/s", anchor="e", fill=MUT, font=f)
        else:
            c.create_text(x["x_bar"], y, text="单核 / 多核对比", anchor="w", fill=MUT, font=f)
            c.create_text(x["x_st"], y, text="单核", anchor="e", fill=MUT, font=f)
            c.create_text(x["x_mt"], y, text="多核", anchor="e", fill=MUT, font=f)
            c.create_text(x["x_cores"], y, text="核心", anchor="e", fill=MUT, font=f)
        c.create_text(x["x_tdp"], y, text="功耗 W", anchor="e", fill=MUT, font=f)
        c.create_text(x["x_tier"], y, text="档位", anchor="w", fill=MUT, font=f)
        c.create_text(x["x_year"], y, text="年份", anchor="e", fill=MUT, font=f)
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
        if self.is_src():
            self.draw_src(w)
            return
        rows = getattr(self, "rows_cache", [])
        c.configure(scrollregion=(0, 0, w, max(len(rows) * ROW_H, 10)))
        if not rows:
            c.create_text(w // 2, 120, text="没有匹配的型号，换个关键词试试",
                          fill=MUT, font=self.f_txt)
            return
        if self.is_ai():
            self.draw_ai(w, rows)
            return

        mi = self.main_idx()
        max_score = max([r[mi] for r in self.data() if r[mi] > 0] or [1])
        x = self._cols(w)
        bold9 = ("Microsoft YaHei UI", 9, "bold")
        small9 = ("Microsoft YaHei UI", 9)

        for i, r in enumerate(rows):
            name, plat, a1, a2, a3, a4, year, brand, tag, note = r
            y0, y1 = i * ROW_H, i * ROW_H + ROW_H
            mid = y0 + ROW_H // 2

            if self.key_of(r) in self.sel:
                c.create_rectangle(0, y0, w, y1, fill=SEL, outline="")
            elif i % 2 == 1:
                c.create_rectangle(0, y0, w, y1, fill="#fafbfd", outline="")
            c.create_line(0, y1 - 1, w, y1 - 1, fill="#f0f3f7")

            c.create_oval(14, mid - 4, 22, mid + 4, fill=BRAND.get(brand, MUT), outline="")

            txt = name
            while self.f_name.measure(txt) > 190 and len(txt) > 4:
                txt = txt[:-2]
            if txt != name:
                txt += "…"
            c.create_text(30, mid, text=txt, anchor="w", fill=INK, font=self.f_name)
            if note:
                c.create_text(x["x_plat"] - 8, mid, text="⋯", anchor="e",
                              fill="#9db0c9", font=("Microsoft YaHei UI", 10, "bold"))

            is_dt = plat == "台式"
            c.create_rectangle(x["x_plat"], mid - 10, x["x_plat"] + 50, mid + 10,
                               fill=DT_SOFT if is_dt else NB_SOFT, outline="")
            c.create_text(x["x_plat"] + 25, mid, text=plat, fill=DT if is_dt else NB,
                          font=("Microsoft YaHei UI", 8, "bold"))

            if tag:
                tw = self.f_sm.measure(tag) + 12
                c.create_rectangle(x["x_tag"], mid - 9, x["x_tag"] + tw, mid + 9,
                                   fill=TAG_COLOR.get(tag, "#8a94a3"), outline="")
                c.create_text(x["x_tag"] + tw / 2, mid, text=tag, fill="#ffffff",
                              font=("Microsoft YaHei UI", 8, "bold"))

            bw = 0 if r[mi] <= 0 else max(3, int(x["bar_area"] * r[mi] / max_score))
            c.create_rectangle(x["x_bar"], mid - 4, x["x_bar"] + x["bar_area"], mid + 4,
                               fill=BAR_TRACK, outline="")
            if bw:
                c.create_rectangle(x["x_bar"], mid - 4, x["x_bar"] + bw, mid + 4,
                                   fill="#2f8ff0" if brand == "Intel" else BRAND.get(brand, DT),
                                   outline="")

            if self.tab == "gpu":
                score, vram, bwv, tdp = r[2], r[3], r[4], r[5]
                c.create_text(x["x_score"], mid,
                              text=("%d" % score) if score > 0 else "待定 N/A",
                              anchor="e", fill=SUB if score > 0 else MUT, font=bold9)
                c.create_text(x["x_vram"], mid, text=("%gG" % vram) if vram else "共享",
                              anchor="e", fill=SUB, font=small9)
                c.create_text(x["x_bw"], mid, text=("%d" % bwv) if bwv else "—",
                              anchor="e", fill=SUB, font=small9)
                c.create_text(x["x_tdp"], mid, text="%dW" % tdp, anchor="e", fill=MUT,
                              font=small9)
            else:
                mt, st, cores, tdp = r[2], r[3], r[4], r[5]
                st_main = self.tab == "cpu_st"
                c.create_text(x["x_st"], mid, text="%d" % st, anchor="e",
                              fill=SUB if st_main else MUT,
                              font=bold9 if st_main else small9)
                c.create_text(x["x_mt"], mid, text="%d" % mt, anchor="e",
                              fill=SUB if not st_main else MUT,
                              font=small9 if st_main else bold9)
                c.create_text(x["x_cores"], mid, text=("%d 核" % cores) if cores else "—",
                              anchor="e", fill=SUB, font=small9)
                c.create_text(x["x_tdp"], mid, text=("%dW" % tdp) if tdp else "—",
                              anchor="e", fill=MUT, font=small9)

            t = tier_of(self.tab, r[mi]) if r[mi] > 0 else "待定"
            c.create_rectangle(x["x_tier"], mid - 9, x["x_tier"] + 56, mid + 9,
                               fill=TIER_COLOR.get(t, "#8892a0"), outline="")
            c.create_text(x["x_tier"] + 28, mid, text=t, fill="#ffffff",
                          font=("Microsoft YaHei UI", 8, "bold"))
            c.create_text(x["x_year"], mid, text=str(year), anchor="e", fill=MUT,
                          font=self.f_sm)

    def draw_ai(self, w, rows):
        c = self.cv
        x = self._cols(w)
        max_tf = max(r[2] for r in AI)
        for i, r in enumerate(rows):
            name, kind, tf, vram, bwv, year, brand, tag, note = r
            y0, y1 = i * ROW_H, i * ROW_H + ROW_H
            mid = y0 + ROW_H // 2
            if i % 2 == 1:
                c.create_rectangle(0, y0, w, y1, fill="#fafbfd", outline="")
            c.create_line(0, y1 - 1, w, y1 - 1, fill="#f0f3f7")
            c.create_oval(14, mid - 4, 22, mid + 4, fill=BRAND.get(brand, MUT), outline="")

            txt = name
            while self.f_name.measure(txt) > 190 and len(txt) > 4:
                txt = txt[:-2]
            if txt != name:
                txt += "…"
            c.create_text(30, mid, text=txt, anchor="w", fill=INK, font=self.f_name)
            if note:
                c.create_text(x["x_kind"] - 8, mid, text="⋯", anchor="e",
                              fill="#9db0c9", font=("Microsoft YaHei UI", 10, "bold"))

            kw = self.f_sm.measure(kind) + 14
            c.create_rectangle(x["x_kind"], mid - 9, x["x_kind"] + kw, mid + 9,
                               fill=AI_KIND_COLOR.get(kind, "#8892a0"), outline="")
            c.create_text(x["x_kind"] + kw / 2, mid, text=kind, fill="#ffffff",
                          font=("Microsoft YaHei UI", 8, "bold"))

            bw_px = max(3, int(x["bar_area"] * tf / max_tf))
            c.create_rectangle(x["x_bar"], mid - 4, x["x_bar"] + x["bar_area"], mid + 4,
                               fill=BAR_TRACK, outline="")
            c.create_rectangle(x["x_bar"], mid - 4, x["x_bar"] + bw_px, mid + 4,
                               fill=BRAND.get(brand, DT), outline="")
            c.create_text(x["x_tf"], mid, text="%g" % tf, anchor="e", fill=SUB,
                          font=("Microsoft YaHei UI", 9, "bold"))
            c.create_text(x["x_vram"], mid, text="%dG" % vram, anchor="e", fill=SUB,
                          font=self.f_sm)
            c.create_text(x["x_bw"], mid, text="%d GB/s" % bwv, anchor="e", fill=SUB,
                          font=self.f_sm)
            c.create_text(x["x_year"], mid, text=str(year), anchor="e", fill=MUT,
                          font=self.f_sm)

    def draw_src(self, w):
        c = self.cv
        wrap_w = max(360, w - 380)
        y = 10
        for i, (name, url, what, note) in enumerate(SOURCES):
            box_h = 84
            c.create_rectangle(8, y, w - 8, y + box_h, fill="#fbfcfe", outline=LINE)
            c.create_text(20, y + 16, text="%d. %s" % (i + 1, name), anchor="w", fill=INK,
                          font=("Microsoft YaHei UI", 10, "bold"))
            c.create_text(20, y + 38, text=url, anchor="w", fill=DT,
                          font=("Microsoft YaHei UI", 9), tags=("src:%d" % i,))
            lines, line = [], ""
            for ch in note:
                if self.f_sm.measure(line + ch) > wrap_w:
                    lines.append(line)
                    line = ch
                else:
                    line += ch
            if line:
                lines.append(line)
            for j, ln in enumerate(lines[:2]):
                c.create_text(20, y + 56 + j * 16, text=ln, anchor="w", fill=SUB, font=self.f_sm)
            c.create_text(w - 20, y + 16, text=what, anchor="e", fill=MUT, font=self.f_sm)
            y += box_h + 8
        c.configure(scrollregion=(0, 0, w, y + 20))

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
        note = rows[idx][8] if self.is_ai() else rows[idx][9]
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
            for t in self.cv.gettags(item[0]):
                if t.startswith("src:"):
                    webbrowser.open(SOURCES[int(t.split(":")[1])][1])
                    return
        if self.is_ai():
            return
        rows = getattr(self, "rows_cache", [])
        if not rows:
            return
        idx = int(self.cv.canvasy(e.y)) // ROW_H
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
        mi = self.main_idx()
        lookup = {}
        for r in GPU:
            lookup["gpu|%s" % r[0]] = r
        for r in CPU:
            lookup["cpu_st|%s" % r[0]] = r
            lookup["cpu_mt|%s" % r[0]] = r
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
        base = picked[0][mi]
        for i, r in enumerate(picked):
            ratio = "基准" if i == 0 else "%.2f×" % (r[mi] / base if base else 0)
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
    tab = "gpu"
    jump = None
    for a in sys.argv[1:]:
        if a in SUBHEAD:
            tab = a
        elif a.isdigit():
            jump = int(a) / 100.0
    App(tab, jump).mainloop()
