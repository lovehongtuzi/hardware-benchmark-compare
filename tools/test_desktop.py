#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""桌面版数据自检（v3.4）。

直接 import desktop/hardware_compare.py 里的内联表，检查条数、版本、分档阈值，
以及本轮最容易出错的几条排序关系（老卡 vs 现代卡）。

用法：python tools/test_desktop.py
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "desktop"))

import hardware_compare as hc  # noqa: E402

fails = []


def chk(cond, msg):
    if not cond:
        fails.append(msg)


chk(hc.VERSION == "3.4", "VERSION 应为 3.4，实际 %r" % hc.VERSION)
chk(len(hc.GPU) == 119, "显卡应为 119 条，实际 %d" % len(hc.GPU))
chk(len(hc.SOURCES) == 11, "来源应为 11 条，实际 %d" % len(hc.SOURCES))
chk(hc.TIERS["gpu"] == [0, 4000, 9000, 15000, 21000, 30000, 36000],
    "显卡分档阈值不对：%r" % (hc.TIERS["gpu"],))

g = {r[0]: r[2] for r in hc.GPU}

# v3.4：全表改 topcpu 原始值，GTX 980 Ti 5,789，RTX 2060 台式 7,572
chk(g.get("GTX 980 Ti") == 5789, "GTX 980 Ti 应为 5789，实际 %r" % g.get("GTX 980 Ti"))
chk(g.get("RTX 2060") == 7572, "RTX 2060 应为 7572，实际 %r" % g.get("RTX 2060"))
chk(g["RTX 2060"] > g["GTX 980 Ti"] * 1.25,
    "RTX 2060 应明显快于 GTX 980 Ti（现在 %d vs %d）" % (g["RTX 2060"], g["GTX 980 Ti"]))
chk(g["GTX 1070"] > g["GTX 980 Ti"], "GTX 1070 应快于 GTX 980 Ti")

# 同架构顺序：XT 高于非 XT，旗舰高于次旗舰
chk(g["RX 9060 XT 16G"] > g["RX 6600"], "RX 9060 XT 应高于 RX 6600")
chk(g["RTX 5090"] > g["RTX 4090"] > g["RTX 5080"] > g["RTX 4070"] > g["RTX 2060"],
    "NVIDIA 桌面主序不对")
chk(g["RTX 4090 笔记本"] < g["RTX 4090"], "4090 笔记本应低于 4090 台式")
chk(g["RTX 4090 笔记本"] > g["RTX 4070"], "4090 笔记本应高于 RTX 4070 台式")

# 档位换算
chk(hc.tier_of("gpu", 49846) == "旗舰", "5090 应为旗舰")
chk(hc.tier_of("gpu", 7631) == "入门", "RTX 2060 应为入门")
chk(hc.tier_of("gpu", 5058) == "入门", "GTX 980 Ti 应为入门")

# 待定行：分数必须为 0，且备注写明理由
pend = [r for r in hc.GPU if r[8] == "待定"]
chk(len(pend) == 8, "待定行数量异常：%d" % len(pend))
chk(all(r[2] == 0 for r in pend), "待定行分数必须为 0")
chk(all("待定" in r[9] for r in pend), "待定行备注必须写明理由")
chk(all(r[2] > 0 for r in hc.GPU if r[8] != "待定"), "非待定行分数必须为正")
chk(all(len(r) == 11 for r in hc.GPU), "显卡行应为 11 字段（含跑分日期）")
chk(all(r[10] == "2026-12-30" for r in hc.GPU if r[2] > 0), "有分数的行跑分日期应为 2026-12-30")
chk(all(r[10] == "" for r in hc.GPU if r[2] == 0), "待定行不应有跑分日期")

# 全表不许有负分、重复型号
names = [r[0] for r in hc.GPU]
chk(len(names) == len(set(names)), "显卡型号有重名")
chk(all(r[2] >= 0 for r in hc.GPU), "显卡分不许为负")

if fails:
    print("自检未通过（%d 项）：" % len(fails))
    for f in fails:
        print("  - " + f)
    sys.exit(1)

print("桌面版自检通过：v%s / 显卡 %d 条 / 来源 %d 条 / 阈值 %r"
      % (hc.VERSION, len(hc.GPU), len(hc.SOURCES), hc.TIERS["gpu"]))
