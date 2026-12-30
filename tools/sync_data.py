#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 data/hardware.json 生成两个前端的内联数据表。

data/hardware.json 是唯一的真源（数据 + 口径 + 档位阈值），
桌面版 Python 和手机版 Dart 的内联表都由本脚本回写，改数据只改 JSON。

用法：
    python3 tools/sync_data.py           # 写入两个源文件
    python3 tools/sync_data.py --check    # 只检查是否与 JSON 一致（CI 用），不一致返回 1
"""
import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSON_PATH = os.path.join(ROOT, "data", "hardware.json")
PY_PATH = os.path.join(ROOT, "desktop", "hardware_compare.py")
DART_PATH = os.path.join(ROOT, "android", "lib", "main.dart")

PY_GPU = re.compile(r"GPU = \[\n.*?\n\]", re.S)
PY_CPU = re.compile(r"CPU = \[\n.*?\n\]", re.S)
DART_GPU = re.compile(r"const List<Hw> kGpu = \[\n.*?\n\];", re.S)
DART_CPU = re.compile(r"const List<Hw> kCpu = \[\n.*?\n\];", re.S)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def load_rows():
    d = json.loads(read(JSON_PATH))
    for key in ("gpu", "cpu"):
        for row in d[key]:
            if len(row) != 6:
                raise SystemExit("%s 行格式应为 [型号, 平台, 跑分, 年份, 厂商, 可信度]：%r" % (key, row))
            if row[1] not in d["platforms"]:
                raise SystemExit("未知平台 %r（应为 %s）" % (row[1], d["platforms"]))
            if row[4] not in d["brands"]:
                raise SystemExit("未知厂商 %r（应为 %s）" % (row[4], d["brands"]))
            if row[5] not in d["conf_labels"]:
                raise SystemExit("未知可信度 %r（应为 %s）" % (row[5], list(d["conf_labels"])))
    return d


def py_table(var, rows):
    body = "\n".join(
        '    ("%s", "%s", %d, %d, "%s", "%s"),' % tuple(row) for row in rows
    )
    return "%s = [\n%s\n]" % (var, body)


def dart_table(var, rows):
    body = "\n".join(
        '  Hw("%s", %s, %d, %d, "%s", "%s"),'
        % (row[0], "true" if row[1] == "台式" else "false", row[2], row[3], row[4], row[5])
        for row in rows
    )
    return "const List<Hw> %s = [\n%s\n];" % (var, body)


def build():
    d = load_rows()
    py_src = read(PY_PATH)
    dart_src = read(DART_PATH)
    new_py = PY_GPU.sub(lambda m: py_table("GPU", d["gpu"]), py_src, count=1)
    new_py = PY_CPU.sub(lambda m: py_table("CPU", d["cpu"]), new_py, count=1)
    new_dart = DART_GPU.sub(lambda m: dart_table("kGpu", d["gpu"]), dart_src, count=1)
    new_dart = DART_CPU.sub(lambda m: dart_table("kCpu", d["cpu"]), new_dart, count=1)
    if "GPU = [" not in new_py or "CPU = [" not in new_py:
        raise SystemExit("桌面版 Python 数据表定位失败，检查 %s" % PY_PATH)
    if "kGpu" not in new_dart or "kCpu" not in new_dart:
        raise SystemExit("手机版 Dart 数据表定位失败，检查 %s" % DART_PATH)
    return (PY_PATH, py_src, new_py), (DART_PATH, dart_src, new_dart)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="只校验，不写文件")
    args = ap.parse_args()

    stale = []
    for path, old, new in build():
        if old != new:
            stale.append(os.path.relpath(path, ROOT))
            if not args.check:
                write(path, new)
    if args.check:
        if stale:
            print("与 data/hardware.json 不一致：%s" % ", ".join(stale))
            return 1
        print("两个前端的数据表都与 data/hardware.json 一致")
        return 0
    print("已同步：%s" % (", ".join(stale) if stale else "无需改动"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
