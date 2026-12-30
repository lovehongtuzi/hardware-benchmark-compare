#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""数据完整性检查：命名唯一、跑分单调、档位覆盖、可信度与标签合法、AI 表字段合理。

用法：python3 tools/check_data.py
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import sync_data  # noqa: E402  复用同一套解析与定位逻辑

TAGS = {"", "核显", "老卡", "老卡·折算", "魔改", "中国特供", "早年", "常用至强"}
AI_KINDS = {"数据中心", "工作站", "特供", "消费卡"}


def tier_of(kind, score, tiers):
    for lo, hi, name in tiers[kind]:
        if score >= lo and (hi is None or score < hi):
            return name
    return "?"


def main():
    data = sync_data.load_rows()
    fails = []

    for kind in ("gpu", "cpu"):
        rows = data[kind]
        names = [r[0] for r in rows]
        keys = ["%s|%s" % (r[0], r[1]) for r in rows]

        if len(names) != len(set(names)):
            fails.append("%s: 型号有重名 %s" % (
                kind, sorted({n for n in names if names.count(n) > 1})))
        if len(keys) != len(set(keys)):
            fails.append("%s: 型号+平台 有重复" % kind)
        if len(rows) < 20:
            fails.append("%s: 数据太少（%d 条），疑似解析失败" % (kind, len(rows)))

        for row in rows:
            name, plat, score, year, brand, conf, tag, note = row[:8]
            st = row[8] if len(row) > 8 else 0
            if kind == "cpu" and not (isinstance(st, int) and st > 0):
                fails.append("cpu/%s: 缺单线程分" % name)
            if kind == "cpu" and st >= score:
                fails.append("cpu/%s: 单线程分 %r 不应大于总分 %r" % (name, st, score))
            if score <= 0:
                fails.append("%s/%s: 跑分必须为正数，实际 %r" % (kind, name, score))
            if not (2000 <= year <= 2026):
                fails.append("%s/%s: 年份 %r 超出合理范围" % (kind, name, year))
            if not name.strip():
                fails.append("%s: 存在空型号" % kind)
            if conf not in data["conf_labels"]:
                fails.append("%s/%s: 可信度 %r 不在 A/B/C 内" % (kind, name, conf))
            if tag not in TAGS:
                fails.append("%s/%s: 标签 %r 未登记（%s）" % (kind, name, tag, sorted(TAGS - {""})))
            if len(note) > 120:
                fails.append("%s/%s: 备注过长（%d 字），应在 120 字内" % (kind, name, len(note)))
            if tier_of(kind, score, data["tiers"]) == "?":
                fails.append("%s/%s: 跑分 %r 未落入任何档位" % (kind, name, score))

        confs = {r[5] for r in rows}
        # 显卡要求 A（实测）与 C（估算）都在；CPU 统一为 PassMark 口径后只有 B/C
        need = {"A", "C"} if kind == "gpu" else {"B", "C"}
        if not need <= confs:
            fails.append("%s: 可信度分级缺失（应为 %s，实际 %s）" % (kind, sorted(need), sorted(confs)))

        scores = sorted(r[2] for r in rows)
        if scores[-1] < 10000:
            fails.append("%s: 最高分只有 %d，量级异常" % (kind, scores[-1]))
        for a, b in zip(scores, scores[1:]):
            if a and b / a > 3.0:
                fails.append("%s: 相邻跑分跳变过大 %d → %d，检查量纲" % (kind, a, b))

    # 至强：v2.1 起只保留常用至强（并入总榜），冷门至强整表删除
    xeon = [r for r in data["cpu"] if r[0].startswith("至强")]
    if not xeon:
        fails.append("cpu: 没有至强条目")
    if not [r for r in xeon if r[6] == "常用至强"]:
        fails.append("cpu: 没有标记为「常用至强」的条目，总榜会缺常用至强")
    if [r for r in xeon if r[6] == "冷门至强"]:
        fails.append("cpu: 仍有「冷门至强」条目，与 v2.1 口径（已删除至强专表）不符")
    if not (20 <= len(xeon) <= 40):
        fails.append("cpu: 常用至强 %d 条，超出 20–40 的预期区间" % len(xeon))

    # 显卡：早年卡与特供卡都要在
    if not [r for r in data["gpu"] if r[6] in ("老卡", "老卡·折算")]:
        fails.append("gpu: 没有早年显卡")
    if not [r for r in data["gpu"] if r[6] == "中国特供"]:
        fails.append("gpu: 没有中国特供/阉割型号")

    # 数据来源页
    srcs = data.get("sources") or []
    if len(srcs) < 6:
        fails.append("sources: 来源少于 6 条（当前 %d）" % len(srcs))
    for x in srcs:
        if not str(x.get("url", "")).startswith("http"):
            fails.append("sources/%s: 链接不合法 %r" % (x.get("name"), x.get("url")))
        if not x.get("note") or not x.get("what"):
            fails.append("sources/%s: 缺少用途或口径说明" % x.get("name"))

    # AI 表
    if len(data["ai"]) < 20:
        fails.append("ai: 只有 %d 条，疑似解析失败" % len(data["ai"]))
    for name, kind, tf, vram, bw, year, brand, conf, note in data["ai"]:
        if kind not in AI_KINDS:
            fails.append("ai/%s: 类别 %r 未登记（%s）" % (name, kind, sorted(AI_KINDS)))
        if not (1 <= tf <= 4000):
            fails.append("ai/%s: 算力 %r TFLOPS 超出合理范围" % (name, tf))
        if not (8 <= vram <= 300):
            fails.append("ai/%s: 显存 %r GB 超出合理范围" % (name, vram))
        if not (100 <= bw <= 10000):
            fails.append("ai/%s: 带宽 %r GB/s 超出合理范围" % (name, bw))
        if conf not in data["conf_labels"]:
            fails.append("ai/%s: 可信度 %r 非法" % (name, conf))
        if not note.strip():
            fails.append("ai/%s: 缺少备注（AI 卡必须写清特供/阉割或用途）" % name)

    for kind in ("gpu", "cpu"):
        tiers = data["tiers"][kind]
        los = [t[0] for t in tiers]
        if los != sorted(los):
            fails.append("%s: 档位阈值未按升序排列" % kind)
        if tiers[-1][1] is not None:
            fails.append("%s: 最高档应为开区间（上限 null）" % kind)

    if fails:
        print("数据检查未通过：")
        for f in fails:
            print("  - " + f)
        return 1

    from collections import Counter
    for kind in ("gpu", "cpu"):
        c = Counter(r[5] for r in data[kind])
        t = Counter(r[6] for r in data[kind] if r[6])
        print("  %s：%d 条｜可信度 %s｜标签 %s"
              % (kind, len(data[kind]),
                 " ".join("%s=%d" % (k, c[k]) for k in sorted(c)),
                 " ".join("%s=%d" % (k, t[k]) for k in sorted(t))))
    print("  ai：%d 条（数据中心/工作站/特供/消费卡四类）" % len(data["ai"]))
    print("数据检查通过：%d 款显卡 / %d 款 CPU（至强 %d，其中常用 %d）/ %d 款 AI 卡"
          % (len(data["gpu"]), len(data["cpu"]), len(xeon),
             len([r for r in xeon if r[6] == "常用至强"]), len(data["ai"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
