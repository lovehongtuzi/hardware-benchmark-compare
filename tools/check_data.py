#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""数据完整性检查：字段数量、名称唯一、数值范围、单核必须小于多核、带宽不超过物理上限、来源齐全。

用法：python3 tools/check_data.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import sync_data  # noqa: E402  复用同一套读取与字段校验逻辑

TAGS = {"", "核显", "老卡", "老卡·折算", "折算", "待定", "魔改", "中国特供", "早年", "常用至强"}
AI_KINDS = {"数据中心", "工作站", "特供", "消费卡"}


def main():
    data = sync_data.load_rows()
    fails = []

    # ---- 显卡
    gpu = data["gpu"]
    names = [r[0] for r in gpu]
    if len(names) != len(set(names)):
        fails.append("gpu: 型号重名 %s" % sorted({n for n in names if names.count(n) > 1}))
    for r in gpu:
        name, plat, score, vram, bw, tdp, year, brand, tag, note, rdate = r
        if score > 0 and not rdate:
            fails.append("gpu/%s: 有分数就必须有跑分日期" % name)
        if score == 0 and rdate:
            fails.append("gpu/%s: 待定行不应有跑分日期" % name)
        if rdate and len(rdate) != 10:
            fails.append("gpu/%s: 跑分日期格式应为 YYYY-MM-DD" % name)
        if score < 0 or (score == 0 and tag != "待定"):
            fails.append("gpu/%s: 3DMark 分必须为正（待定行除外）" % name)
        if not (2000 <= year <= 2026):
            fails.append("gpu/%s: 年份 %r 超范围" % (name, year))
        if tdp <= 0:
            fails.append("gpu/%s: 功耗必须为正" % name)
        if bw < 0 or bw > 8192:
            fails.append("gpu/%s: 带宽 %r GB/s 不合常理" % (name, bw))
        if "核显" not in name and bw == 0:
            fails.append("gpu/%s: 独显不许带宽为 0" % name)
        if "核显" not in name and vram <= 0:
            fails.append("gpu/%s: 独显必须有显存" % name)
        if tag not in TAGS:
            fails.append("gpu/%s: 标签 %r 未登记" % (name, tag))
        if len(note) > 120:
            fails.append("gpu/%s: 备注过长（%d）" % (name, len(note)))

    # ---- CPU
    cpu = data["cpu"]
    cnames = [r[0] for r in cpu]
    if len(cnames) != len(set(cnames)):
        fails.append("cpu: 型号重名 %s" % sorted({n for n in cnames if cnames.count(n) > 1}))
    for r in cpu:
        name, plat, mt, st, cores, tdp, year, brand, tag, note = r
        if mt <= 0 or st <= 0:
            fails.append("cpu/%s: 单核/多核分必须为正" % name)
        if st >= mt:
            fails.append("cpu/%s: 单核 %d 不应 ≥ 多核 %d" % (name, st, mt))
        if cores <= 0:
            fails.append("cpu/%s: 核心数必须为正" % name)
        if tdp <= 0:
            fails.append("cpu/%s: 功耗必须为正" % name)
        if not (2000 <= year <= 2026):
            fails.append("cpu/%s: 年份 %r 超范围" % (name, year))
        if tag not in TAGS:
            fails.append("cpu/%s: 标签 %r 未登记" % (name, tag))

    # ---- AI
    for r in data["ai"]:
        name, kind, tf, vram, bw, year, brand, tag, note = r
        if kind not in AI_KINDS:
            fails.append("ai/%s: 类别 %r 不合法" % (name, kind))
        if tf <= 0 or vram <= 0 or bw <= 0:
            fails.append("ai/%s: 算力/显存/带宽必须为正" % name)
        if not (2015 <= year <= 2027):
            fails.append("ai/%s: 年份 %r 超范围" % (name, year))

    # ---- 分档阈值单调
    for k, th in data["tiers"].items():
        if list(th) != sorted(th) or len(set(th)) != len(th):
            fails.append("tiers.%s 必须严格递增：%r" % (k, th))
        if len(th) != len(data["tier_names"]):
            fails.append("tiers.%s 档位数 %d 与 tier_names %d 不匹配"
                         % (k, len(th), len(data["tier_names"])))

    # ---- 来源
    if len(data["sources"]) < 6:
        fails.append("sources: 少于 6 条")
    for s in data["sources"]:
        if len(s) != 4 or not all(isinstance(x, str) and x for x in s):
            fails.append("sources: 条目格式错误 %r" % (s,))
        elif not s[1].startswith("http"):
            fails.append("sources: 链接必须以 http 开头 %r" % (s[1],))

    # ---- 规模 sanity
    if len(gpu) < 60:
        fails.append("gpu: 只有 %d 条，太少" % len(gpu))
    if len(cpu) < 60:
        fails.append("cpu: 只有 %d 条，太少" % len(cpu))

    if fails:
        print("检查未通过（%d 项）：" % len(fails))
        for f in fails:
            print("  -", f)
        return 1
    print("检查通过：显卡 %d 条 / CPU %d 条 / AI %d 条 / 来源 %d 条"
          % (len(gpu), len(cpu), len(data["ai"]), len(data["sources"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
