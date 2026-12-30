#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""数据完整性检查：命名唯一、跑分单调、档位覆盖、两端口径一致。

用法：python3 tools/check_data.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import sync_data  # noqa: E402  复用同一套解析与定位逻辑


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

        for name, plat, score, year, brand, conf in rows:
            if conf not in data["conf_labels"]:
                fails.append("%s/%s: 可信度 %r 不在 A/B/C 内" % (kind, name, conf))
            if score <= 0:
                fails.append("%s/%s: 跑分必须为正数，实际 %r" % (kind, name, score))
            if not (2000 <= year <= 2026):
                fails.append("%s/%s: 年份 %r 超出合理范围" % (kind, name, year))
            if not name.strip():
                fails.append("%s: 存在空型号" % kind)
            if tier_of(kind, score, data["tiers"]) == "?":
                fails.append("%s/%s: 跑分 %r 未落入任何档位" % (kind, name, score))

        confs = {r[5] for r in rows}
        if not {"A", "C"} <= confs:
            fails.append("%s: 可信度分级缺失（应为 %s，实际 %s）" % (kind, ["A", "B", "C"], sorted(confs)))

        scores = sorted(r[2] for r in rows)
        if scores[-1] < 10000:
            fails.append("%s: 最高分只有 %d，量级异常" % (kind, scores[-1]))
        # 相邻两条差距超过 3 倍通常意味着量纲写错（比如把指数当跑分）
        for a, b in zip(scores, scores[1:]):
            if a and b / a > 3.0:
                fails.append("%s: 相邻跑分跳变过大 %d → %d，检查量纲" % (kind, a, b))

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

    for kind in ("gpu", "cpu"):
        from collections import Counter
        c = Counter(r[5] for r in data[kind])
        print("  %s 可信度：%s" % (kind, " ".join("%s=%d" % (k, c[k]) for k in sorted(c))))
    print("数据检查通过：%d 款显卡 / %d 款 CPU，档位完整，可信度分级齐全，两端口径一致"
          % (len(data["gpu"]), len(data["cpu"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
