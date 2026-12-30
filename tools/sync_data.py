#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 data/hardware.json 生成两个前端的内联数据表。

data/hardware.json 是唯一的真源（数据 + 口径 + 档位阈值 + 可信度分级），
桌面版 Python 和手机版 Dart 的内联表都由本脚本回写，改数据只改 JSON。

行格式（v2.0 起）：
    显卡 / CPU：[型号, 平台, 跑分, 年份, 厂商, 可信度, 标签, 备注]（CPU 第 9 位为单线程分 st）
    AI 算力卡：[型号, 类别, BF16 算力, 显存GB, 带宽GB/s, 年份, 厂商, 可信度, 备注]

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
PY_AI = re.compile(r"AI = \[\n.*?\n\]", re.S)
PY_SRC = re.compile(r"SOURCES = \[\n.*?\n\]", re.S)
DART_GPU = re.compile(r"const List<Hw> kGpu = \[\n.*?\n\];", re.S)
DART_CPU = re.compile(r"const List<Hw> kCpu = \[\n.*?\n\];", re.S)
DART_AI = re.compile(r"const List<AiHw> kAi = \[\n.*?\n\];", re.S)
DART_SRC = re.compile(r"const List<HwSrc> kSources = \[\n.*?\n\];", re.S)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def load_rows():
    d = json.loads(read(JSON_PATH))
    for key, want in (("gpu", (8,)), ("cpu", (8, 9))):
        for row in d[key]:
            if len(row) not in want:
                raise SystemExit("%s 行格式应为 [型号, 平台, 跑分, 年份, 厂商, 可信, 标签, 备注%s]：%r"
                                 % (key, ", 单线程" if key == "cpu" else "", row))
            if row[1] not in d["platforms"]:
                raise SystemExit("未知平台 %r（应为 %s）" % (row[1], d["platforms"]))
            if row[4] not in d["brands"]:
                raise SystemExit("未知厂商 %r（应为 %s）" % (row[4], d["brands"]))
            if row[5] not in d["conf_labels"]:
                raise SystemExit("未知可信度 %r（应为 %s）" % (row[5], list(d["conf_labels"])))
            if not isinstance(row[6], str) or not isinstance(row[7], str):
                raise SystemExit("%s/%s: 标签与备注必须是字符串" % (key, row[0]))
            if len(row) == 9 and not (isinstance(row[8], int) and row[8] > 0):
                raise SystemExit("%s/%s: 单线程分必须是正整数" % (key, row[0]))
    for row in d["ai"]:
        if len(row) != 9:
            raise SystemExit("ai 行格式应为 [型号, 类别, 算力, 显存, 带宽, 年份, 厂商, 可信, 备注]：%r"
                             % (row,))
        if row[6] not in d["brands"]:
            raise SystemExit("ai/%s: 未知厂商 %r" % (row[0], row[6]))
        if row[7] not in d["conf_labels"]:
            raise SystemExit("ai/%s: 未知可信度 %r" % (row[0], row[7]))
    return d


def esc(s):
    return s.replace('"', '\\"')


def py_table(var, rows):
    body = "\n".join(
        '    ("%s", "%s", %d, %d, "%s", "%s", "%s", "%s"%s),'
        % (esc(r[0]), r[1], r[2], r[3], r[4], r[5], esc(r[6]), esc(r[7]),
           (", %d" % r[8]) if len(r) > 8 else "")
        for r in rows
    )
    return "%s = [\n%s\n]" % (var, body)


def py_ai_table(rows):
    body = "\n".join(
        '    ("%s", "%s", %d, %d, %d, %d, "%s", "%s", "%s"),'
        % (esc(r[0]), r[1], r[2], r[3], r[4], r[5], r[6], r[7], esc(r[8]))
        for r in rows
    )
    return "AI = [\n%s\n]" % body


def dart_table(var, rows):
    body = "\n".join(
        '  Hw("%s", %s, %d, %d, "%s", "%s", "%s", "%s"%s),'
        % (esc(r[0]), "true" if r[1] == "台式" else "false", r[2], r[3], r[4], r[5],
           esc(r[6]), esc(r[7]), (", %d" % r[8]) if len(r) > 8 else "")
        for r in rows
    )
    return "const List<Hw> %s = [\n%s\n];" % (var, body)


def dart_ai_table(rows):
    body = "\n".join(
        '  AiHw("%s", "%s", %d, %d, %d, %d, "%s", "%s", "%s"),'
        % (esc(r[0]), r[1], r[2], r[3], r[4], r[5], r[6], r[7], esc(r[8]))
        for r in rows
    )
    return "const List<AiHw> kAi = [\n%s\n];" % body


def py_src_table(sources):
    body = "\n".join(
        '    ("%s", "%s", "%s", "%s"),'
        % (esc(x["name"]), esc(x["url"]), esc(x["what"]), esc(x["note"]))
        for x in sources
    )
    return "SOURCES = [\n%s\n]" % body


def dart_src_table(sources):
    body = "\n".join(
        '  HwSrc("%s", "%s", "%s", "%s"),'
        % (esc(x["name"]), esc(x["url"]), esc(x["what"]), esc(x["note"]))
        for x in sources
    )
    return "const List<HwSrc> kSources = [\n%s\n];" % body


def build():
    d = load_rows()
    py_src = read(PY_PATH)
    dart_src = read(DART_PATH)
    new_py = PY_GPU.sub(lambda m: py_table("GPU", d["gpu"]), py_src, count=1)
    new_py = PY_CPU.sub(lambda m: py_table("CPU", d["cpu"]), new_py, count=1)
    new_py = PY_AI.sub(lambda m: py_ai_table(d["ai"]), new_py, count=1)
    new_py = PY_SRC.sub(lambda m: py_src_table(d["sources"]), new_py, count=1)
    new_dart = DART_GPU.sub(lambda m: dart_table("kGpu", d["gpu"]), dart_src, count=1)
    new_dart = DART_CPU.sub(lambda m: dart_table("kCpu", d["cpu"]), new_dart, count=1)
    new_dart = DART_AI.sub(lambda m: dart_ai_table(d["ai"]), new_dart, count=1)
    new_dart = DART_SRC.sub(lambda m: dart_src_table(d["sources"]), new_dart, count=1)
    for token in ("GPU = [", "CPU = [", "AI = [", "SOURCES = ["):
        if token not in new_py:
            raise SystemExit("桌面版 Python 数据表定位失败（缺 %s），检查 %s" % (token, PY_PATH))
    for token in ("kGpu", "kCpu", "kAi", "kSources"):
        if token not in new_dart:
            raise SystemExit("手机版 Dart 数据表定位失败（缺 %s），检查 %s" % (token, DART_PATH))
    # 替换必须真的写入数据（防止正则没命中却静默通过）
    expects = [
        (new_py, py_table("GPU", d["gpu"]), "桌面显卡表"),
        (new_py, py_table("CPU", d["cpu"]), "桌面上处理器表"),
        (new_py, py_ai_table(d["ai"]), "桌面 AI 表"),
        (new_dart, dart_table("kGpu", d["gpu"]), "手机显卡表"),
        (new_dart, dart_table("kCpu", d["cpu"]), "手机处理器表"),
        (new_dart, dart_ai_table(d["ai"]), "手机 AI 表"),
        (new_py, py_src_table(d["sources"]), "桌面来源表"),
        (new_dart, dart_src_table(d["sources"]), "手机来源表"),
    ]
    for src, expect, name in expects:
        if expect not in src:
            raise SystemExit("%s未写入（数据表块可能格式不符），请检查占位列表" % name)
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
