#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""桌面版数据自检（v3.8）。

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


chk(hc.VERSION == "3.9.3", "VERSION 应为 3.9.3，实际 %r" % hc.VERSION)
chk(len(hc.GPU) == 534, "显卡应为 534 条（v3.9.3 补录 17），实际 %d" % len(hc.GPU))
chk(len(hc.CPU) == 313, "CPU 应为 313 条（v3.8 新增 188），实际 %d" % len(hc.CPU))
chk(len(hc.SOURCES) == 12, "来源应为 12 条，实际 %d" % len(hc.SOURCES))
chk(hc.TIERS["gpu"] == [0, 4000, 9000, 15000, 21000, 30000, 36000],
    "显卡分档阈值不对：%r" % (hc.TIERS["gpu"],))

g = {r[0]: r[2] for r in hc.GPU}

# v3.4：全表改 topcpu 原始值，GTX 980 Ti 5,789，RTX 2060 台式 7,572
chk(g.get("GTX 980 Ti") == 5789, "GTX 980 Ti 应为 5789，实际 %r" % g.get("GTX 980 Ti"))
chk(g.get("RTX 2060") == 7572, "RTX 2060 应为 7572，实际 %r" % g.get("RTX 2060"))
chk(g["RTX 2060"] > g["GTX 980 Ti"] * 1.25,
    "RTX 2060 应明显快于 GTX 980 Ti（现在 %d vs %d）" % (g["RTX 2060"], g["GTX 980 Ti"]))
chk(g["GTX 1070"] > g["GTX 980 Ti"], "GTX 1070 应快于 GTX 980 Ti")

# v3.6：8 条待定补录 7 条（均为 3DMark Time Spy 显卡分原始值，非总分）
chk(g.get("RTX 3080 20G 魔改") == 17386, "3080 20G 魔改应为 17386（B站显卡分），实际 %r" % g.get("RTX 3080 20G 魔改"))
chk(g.get("R9 290X") == 4283, "R9 290X 应为 4283，实际 %r" % g.get("R9 290X"))
chk(g.get("GTX 780 Ti") == 3029, "GTX 780 Ti 应为 3029（ComputerBase），实际 %r" % g.get("GTX 780 Ti"))
chk(g.get("GTX 1060 3G 笔记本") == 4052, "1060 3G 笔记本应为 4052，实际 %r" % g.get("GTX 1060 3G 笔记本"))
chk(g.get("GTX 580") == 850, "GTX 580 应为 850，实际 %r" % g.get("GTX 580"))
_sp = next((r for r in hc.GPU if r[0] == "RX 580 2048SP"), None)
chk(_sp is not None and _sp[3] == 4, "RX 580 2048SP 显存应为 4G（TPU/微星官方，6idc 的16G为聚合错误），实际 %r" % (_sp[3] if _sp else None))
chk(g.get("GTX 570") == 487, "GTX 570 应为 487，实际 %r" % g.get("GTX 570"))
chk(g.get("GTX 950M") == 994, "GTX 950M 应为 994，实际 %r" % g.get("GTX 950M"))

# v3.7：全量三源核对（TopCPU 627 + 6idc 5489 + PassMark 双榜）后的修正与规格纠错
c = {r[0]: r for r in hc.CPU}
chk(c["速龙 II X4 640"][2] == 2269 and c["速龙 II X4 640"][3] == 1213,
    "X4 640 应更正为 2269/1213，实际 %r/%r" % (c["速龙 II X4 640"][2], c["速龙 II X4 640"][3]))
chk(c["奔腾 G5400"][2] == 3743 and c["奔腾 G5400"][3] == 2193, "G5400 分数保持 3743/2193")
chk("估算" not in c["奔腾 G5400"][9], "G5400 备注不得再写换算估算")
chk(c["R9-9950X3D"][2] == 70128 and c["R9-9950X3D"][3] == 4737, "9950X3D 保留 PassMark 官方值")
chk(c["酷睿 Ultra 9 285K"][2] == 67230 and c["酷睿 Ultra 9 285K"][3] == 5088, "285K 保留 PassMark 官方值")

# v3.8：CPU 型号系统补全（125→313，新增 188）。旧行分数不得变动，新行取 6idc 2027-01-01 列表快照
chk("R7-1700" in c and "锐龙 7 1700" not in c, "早期锐龙应统一为 R 前缀（R7-1700）")
chk(c["R7-1700"][2] == 14798 and c["R7-1700"][3] == 1999, "R7-1700 改名后分数不变")
chk(c["R5-2600"][2] == 13158 and c["R3-1200"][2] == 6260, "R5-2600/R3-1200 改名后分数不变")
for nm, mt, st in [
    ("i9-14900KF", 58366, 4684),
    ("i5-12400F", 19445, 3482),
    ("R9-7950X3D", 62366, 4145),
    ("R7-7840HS", 28622, 3750),
    ("酷睿 Ultra 9 185H", 29397, 3698),
    ("R5-4600H", 14222, 2417),
    ("i3-12100F", 14014, 3443),
    ("i7-14790F", 36109, 4376),
]:
    chk(nm in c, "v3.8 应收录 %s" % nm)
    if nm in c:
        chk(c[nm][2] == mt and c[nm][3] == st,
            "%s 应为 %d/%d，实际 %d/%d" % (nm, mt, st, c[nm][2], c[nm][3]))
# 平台判定：移动后缀归笔记本，桌面 F/K 归台式；N100/N95 归笔记本
chk(c["R5-4600H"][1] == "笔记本" and c["i9-14900KF"][1] == "台式", "CPU 平台判定错误")
chk(c["R7-7840HS"][1] == "笔记本" and c["R9-7950X3D"][1] == "台式", "移动 H/HS 与桌面 X3D 平台判定错误")
chk(c["N100"][1] == "笔记本" and c["N95"][1] == "笔记本", "N100/N95 应归笔记本")
# 中国特供标签（5 款）
for nm in ["i5-12490F", "i5-13490F", "i5-14490F", "i7-13790F", "i7-14790F"]:
    chk(c[nm][8] == "中国特供", "%s 应标中国特供，实际 %r" % (nm, c.get(nm, [None] * 9)[8] if nm in c else None))
# i7-14790F 年份经外部取证由源站误标的 2025 校正为 2024
chk(c["i7-14790F"][6] == 2024, "i7-14790F 年份应为 2024，实际 %r" % c["i7-14790F"][6])
# CPU 存储顺序按多核分降序（sync 生成顺序与 JSON 一致）
_mts = [r[2] for r in hc.CPU]
chk(all(_mts[i] >= _mts[i + 1] for i in range(len(_mts) - 1)), "CPU 应按多核分降序排列")
# 型号全局唯一
_cpu_names = [r[0] for r in hc.CPU]
chk(len(_cpu_names) == len(set(_cpu_names)), "CPU 型号有重名")

grow = {r[0]: r for r in hc.GPU}
chk(grow["RTX 5070 笔记本"][3] == 8 and grow["RTX 5070 笔记本"][4] == 384,
    "5070 笔记本应为 8GB/384GB/s，实际 %r/%r" % (grow["RTX 5070 笔记本"][3], grow["RTX 5070 笔记本"][4]))
for nm in ["GTX 770", "GTX 760", "GTX 680", "GTX 670", "GTX 750 Ti"]:
    chk(grow[nm][3] == 2, "%s 公版显存应为 2GB，实际 %r" % (nm, grow[nm][3]))
chk(grow["GTX 660 Ti"][3] == 2, "GTX 660 Ti 公版显存应为 2GB")
chk(grow["GTX 960 4G"][3] == 4, "GTX 960 4G 规格应保留")
chk(grow["GT 940MX 笔记本"][3] == 2 and grow["GT 940MX 笔记本"][4] == 14,
    "940MX 榜单 579 分对应 DDR3 2G/14GB/s，应归位，实际 %r/%r"
    % (grow["GT 940MX 笔记本"][3], grow["GT 940MX 笔记本"][4]))
chk(g["RTX 3060 12G"] == 8754, "3060 12G 应为 8754（topcpu 12GB 条目）")

# 补录行的相对顺序要符合常识，防止录错成总分/异测试
chk(g["GTX 780 Ti"] > g["GTX 780"], "GTX 780 Ti 应高于 GTX 780")
chk(g["GTX 580"] > g["GTX 570"], "GTX 580 应高于 GTX 570")
chk(g["RTX 3080 20G 魔改"] < g["RTX 3080 10G"], "3080 20G 魔改应略低于原版 3080 10G（%d vs %d）"
    % (g["RTX 3080 20G 魔改"], g["RTX 3080 10G"]))
# 290X 与 1060 6G 同档（4,283 vs 4,203），若录成总分/异测试会明显偏离
chk(3800 < g["R9 290X"] < 4800, "R9 290X 显卡分应在 3800–4800 区间，实际 %d" % g["R9 290X"])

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

# 待定行：HD 6970（不支持 DX12）+ v3.9.3 隔离的 7 张源站串分极端离群老卡
pend = [r for r in hc.GPU if r[8] == "待定"]
_pend_names = {"HD 6970", "HD 4350", "HD 5570", "9500 GT", "HD 6850",
               "HD 5670", "HD 7650M 笔记本", "GT 330M 笔记本"}
chk(len(pend) == 8, "待定行应为 8 条（HD6970 + 7 张串分老卡），实际 %d：%r"
    % (len(pend), [r[0] for r in pend]))
chk({r[0] for r in pend} == _pend_names,
    "待定行名单不符，差异：%r" % ({r[0] for r in pend} ^ _pend_names))
chk(all(r[2] == 0 for r in pend), "待定行分数必须为 0")
chk(all("待定" in r[9] for r in pend), "待定行备注必须写明理由")
chk(all(r[2] > 0 for r in hc.GPU if r[8] != "待定"), "非待定行分数必须为正")
chk(all(len(r) == 10 for r in hc.GPU), "显卡行应为 10 字段（v3.5 去掉跑分日期）")

# 来源页不得再出现已 404 的 NotebookCheck GPU 数据库条目
chk(not any("notebookcheck.net/GPU-Benchmarks.100.0.html" in s[1] for s in hc.SOURCES),
    "已删除的 NotebookCheck GPU 数据库来源不应仍在 SOURCES")
chk(any("computerbase.de" in s[1] for s in hc.SOURCES), "应新增 ComputerBase 来源")
chk(any("bilibili.com" in s[1] for s in hc.SOURCES), "应新增哔哩哔哩来源")

# 全表不许有负分、重复型号
names = [r[0] for r in hc.GPU]
chk(len(names) == len(set(names)), "显卡型号有重名")
chk(all(r[2] >= 0 for r in hc.GPU), "显卡分不许为负")

# v3.9：显卡系统扩充（119→517，新增 398）。跑分同榜 TopCPU 2026-12-31 快照，规格以 6idc 详情为准
_v39 = hc.GPU[119:517]
chk(len(_v39) == 398, "v3.9 段应为 398 行，实际 %d" % len(_v39))
chk(all(r[2] > 0 for r in _v39 if r[8] != "待定"), "v3.9 段非待定行分数必须为正")
chk(all(len(r) == 10 for r in _v39), "v3.9 段必须为 10 字段")
# v3.9.3：末尾补录 17 行（517→534），分数原样取自 TopCPU 榜单快照
_v393 = hc.GPU[517:]
chk(len(_v393) == 17, "v3.9.3 补录应为 17 行，实际 %d" % len(_v393))
chk(all(r[2] > 0 for r in _v393), "v3.9.3 补录行分数必须为正")
chk(all(len(r) == 10 for r in _v393), "v3.9.3 补录行必须为 10 字段")
_legal_tags = {"", "核显", "老卡", "老卡·折算", "折算", "待定", "魔改",
               "中国特供", "早年", "常用至强", "专业卡"}
chk({r[8] for r in hc.GPU} <= _legal_tags, "存在未登记标签：%r"
    % ({r[8] for r in hc.GPU} - _legal_tags))
chk(sum(1 for r in hc.GPU if r[8] == "专业卡") == 103,
    "专业卡应为 103 张，实际 %d" % sum(1 for r in hc.GPU if r[8] == "专业卡"))
for r in _v39:
    if r[8] == "核显":
        chk(r[3] == 0 and r[4] == 0 and r[5] == 0, "新核显显存/带宽/功耗应为 0：%s" % r[0])
_g = {r[0]: r for r in hc.GPU}
def _chk_row(nm, want):
    r = _g.get(nm)
    chk(r is not None and tuple(r[2:7]) == want,
        "%s 应为 (分,显存,带宽,TDP,年份)=%r，实际 %r" % (nm, want, None if r is None else tuple(r[2:7])))
_chk_row("RTX PRO 6000 Blackwell", (42269, 96, 1792, 600, 2025))
_chk_row("RTX PRO 5000 Blackwell 48G", (33196, 48, 1344, 300, 2025))
_chk_row("RTX PRO 5000 Blackwell 24G 笔记本", (21481, 24, 896, 175, 2025))
_chk_row("RTX PRO 4000 Blackwell 笔记本", (16236, 16, 896, 175, 2025))
chk(_g["Quadro P5000"][4] == 288 and _g["Quadro P4000"][4] == 243,
    "Quadro P5000/P4000 带宽应按 NVIDIA 官方 datasheet 更正为 288/243，实际 %d/%d"
    % (_g["Quadro P5000"][4], _g["Quadro P4000"][4]))
chk(_g["RX 6300"][6] == 2022 and _g["RX 6300"][4] == 128,
    "RX 6300 年份应为 2022、带宽 128，实际 %d/%d" % (_g["RX 6300"][6], _g["RX 6300"][4]))
chk(_g["FirePro M5100 笔记本"][1] == "笔记本", "FirePro M5100（移动 MXM）应归笔记本")
chk(_g["RX 7700S 笔记本"][1] == "笔记本" and _g["RX 7700S 笔记本"][3] == 8,
    "RX 7700S 移动版平台/显存错误")
for _skip in ["RTX PRO 6000 Blackwell Max-Q 笔记本", "Quadro P4000 Max-Q 16G 笔记本"]:
    chk(_skip not in _g, "串页/规格矛盾型号不应入库：%s" % _skip)
chk(not any(n.startswith("RTX 1000 Ada") for n in _g), "RTX 1000 Ada 详情串页卡应跳过")
for _m in ["P104 100 魔改", "P106 100 魔改", "P106 090 魔改"]:
    chk(_m in _g and _g[_m][8] == "魔改", "矿卡魔改行缺失或标签错误：%s" % _m)
chk(sum(1 for r in hc.GPU if r[0].startswith("RTX 5090D")) == 2, "5090D 开头行必须仍为 2（5090D / 5090D V2）")
chk(sum(1 for r in hc.GPU if r[0] == "RTX 4090D") == 1, "RTX 4090D 必须仍为 1 行")
chk(all(r[1] in ("台式", "笔记本", "数据中心") for r in hc.GPU), "存在非法平台值")
chk(all(r[7] in ("NVIDIA", "AMD", "Intel", "华为") for r in hc.GPU), "存在非法品牌值")

# ---- v3.9.3：带宽/容量规格纠错（厂商官方 + TechPowerUp 核验，分数不动） ----
for _n, _bw in [("GTX 1080", 320), ("GTX 1080 Ti", 484), ("RX Vega 64", 484),
                ("RX Vega 56", 410), ("R9 390", 384), ("GTX 1650", 128),
                ("GTX 1650 笔记本", 192), ("RTX 3060 笔记本 130W", 336),
                ("RTX 4060", 272), ("GT 1030", 48), ("RTX 3050 笔记本 95W", 192)]:
    chk(_g[_n][4] == _bw, "%s 带宽应为 %d，实际 %r" % (_n, _bw, _g[_n][4]))
chk(_g["HD 7750"][3] == 1 and _g["GT 640"][3] == 2, "HD 7750 应为 1G、GT 640 应为 2G")
# 明确不改的反例（防止后续误改）：4090 笔记本 256bit/18Gbps=576 经 TPU 与 Notebookcheck 双源确认
chk(_g["RTX 4090 笔记本"][4] == 576, "RTX 4090 笔记本带宽 576 经核验正确，不得改")

# ---- v3.9.3：17 款补录行 (分数,显存,带宽,TDP,年份) 锁定，分数逐字来自榜单快照 ----
for _n, _want in [
    ("RX 570", (3851, 4, 224, 150, 2017)),
    ("RX 470", (3679, 4, 211, 120, 2016)),
    ("HD 7950", (1969, 3, 240, 200, 2012)),
    ("R9 Nano", (4677, 4, 512, 175, 2015)),
    ("Arc A350", (3239, 4, 124, 25, 2022)),
    ("Xe DG1", (1484, 4, 68, 28, 2021)),
    ("RX 560 XT", (3561, 4, 211, 150, 2019)),
    ("RX 580 Mobile", (3553, 8, 256, 100, 2017)),
    ("GTX 1080 笔记本", (7093, 8, 320, 150, 2016)),
    ("RTX 2080 SUPER 笔记本", (10487, 8, 448, 150, 2020)),
    ("RTX 2070 SUPER 笔记本", (8409, 8, 448, 115, 2020)),
    ("Arc A550M", (5235, 8, 224, 80, 2022)),
    ("Arc A350M", (2749, 4, 112, 35, 2022)),
    ("RTX 3080 16G 笔记本", (11991, 16, 448, 150, 2021)),
    ("MX450 30.5W 10Gbps", (2127, 2, 80, 30, 2020)),
    ("MX450 30.5W 8Gbps", (1968, 2, 64, 30, 2020)),
    ("MX450 25W", (1706, 2, 80, 25, 2020)),
]:
    _chk_row(_n, _want)

# ---- v3.9.3：搜索归一化纯函数（单位 / 中文功耗 / 常规不回归） ----
chk(hc.search_norm("256GB/s") == "256", "带宽 GB/s 应归一为 256，实际 %r" % hc.search_norm("256GB/s"))
chk(hc.search_norm("256gbs") == "256", "gbs 应归一为 256，实际 %r" % hc.search_norm("256gbs"))
chk(hc.search_norm("256gbps") == "256", "gbps 应归一为 256，实际 %r" % hc.search_norm("256gbps"))
chk(hc.search_norm("256bit") == "256", "位宽 bit 应归一为 256，实际 %r" % hc.search_norm("256bit"))
chk(hc.search_norm("185瓦") == "185w", "中文瓦应转为 w，实际 %r" % hc.search_norm("185瓦"))
chk(hc.search_norm("RX 580 8G") == "rx5808g", "常规归一化不应回归，实际 %r" % hc.search_norm("RX 580 8G"))

# ---- v3.9.3：rows() 端到端搜索（不实例化 Tk，用 SimpleNamespace 充当 self） ----
import types as _types


def _fake_rows(tab, q):
    f = _types.SimpleNamespace()
    f._ph = False
    f.tab = tab
    f.brand = "all"
    f.flt = "all"
    f.sort = "score"
    f.var_q = _types.SimpleNamespace(get=lambda: q)
    f.is_src = lambda: False
    f.is_ai = lambda: tab == "ai"
    f.data = lambda: hc.GPU if tab == "gpu" else (hc.AI if tab == "ai" else hc.CPU)
    f.main_idx = lambda: 3 if tab == "cpu_st" else 2
    return hc.App.rows(f)


def _names(tab, q):
    return [r[0] for r in _fake_rows(tab, q)]


chk(any(r[0] == "RX 580 8G" for r in _fake_rows("gpu", "185瓦")), "桌面搜 185瓦 应命中 RX 580 8G")
chk(any(r[0] == "RX 580 8G" for r in _fake_rows("gpu", "185w")), "桌面搜 185w 应命中 RX 580 8G")
chk(any(r[0] == "RX 580 8G" for r in _fake_rows("gpu", "256gb/s")), "桌面搜 256gb/s 应命中 RX 580 8G")
chk(any(r[0] == "RTX 5090D" for r in _fake_rows("gpu", "48052")), "桌面搜显卡分 48052 应命中 RTX 5090D")
chk(any(r[0] == "RTX 5090D" for r in _fake_rows("gpu", "旗舰")), "桌面搜档位 旗舰 应命中 RTX 5090D")
_nv = _fake_rows("gpu", "英伟达")
chk(bool(_nv) and all(r[7] == "NVIDIA" for r in _nv), "桌面搜 英伟达 应只命中 NVIDIA 行")
chk(any(r[0] == "R9-9950X3D" for r in _fake_rows("cpu_st", "锐龙")), "桌面 CPU 搜 锐龙 应命中 9950X3D")
chk(any(r[0] == "i5-12400F" for r in _fake_rows("cpu_st", "酷睿")), "桌面 CPU 搜 酷睿 应命中 i5-12400F")
chk(any(r[0] == "R9-9950X3D" for r in _fake_rows("cpu_st", "170w")), "桌面 CPU 搜 170w 应命中 9950X3D")
chk(all("48G" not in n for n in _names("gpu", "8g")), "桌面容量词 8g 不得误中 48G")

if fails:
    print("自检未通过（%d 项）：" % len(fails))
    for f in fails:
        print("  - " + f)
    sys.exit(1)

print("桌面版自检通过：v%s / 显卡 %d 条 / CPU %d 条 / 来源 %d 条 / 阈值 %r"
      % (hc.VERSION, len(hc.GPU), len(hc.CPU), len(hc.SOURCES), hc.TIERS["gpu"]))
