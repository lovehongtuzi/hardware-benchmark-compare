#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 data/hardware.json 生成两个前端的内联数据表。

data/hardware.json 是唯一真源（数据 + 口径 + 分档阈值），桌面版 Python 与手机版 Dart
的内联表都由本脚本回写，改数据只改 JSON。

行格式（v3.0 起）：
    显卡：[型号, 平台, 3DMark分, 显存GB, 带宽GB/s, 功耗W, 年份, 厂商, 标签, 备注, 跑分日期]
    CPU ：[型号, 平台, 多核分, 单核分, 核心数, 功耗W, 年份, 厂商, 标签, 备注]
    AI  ：[型号, 类别, BF16算力, 显存GB, 带宽GB/s, 年份, 厂商, 标签, 备注]

用法：
    python3 tools/sync_data.py           # 写入两个源文件
    python3 tools/sync_data.py --check   # 只检查是否与 JSON 一致（CI 用），不一致返回 1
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
    for key, n in (("gpu", 11), ("cpu", 10), ("ai", 9)):
        for row in d[key]:
            if len(row) != n:
                raise SystemExit("%s 行格式应为 %d 个字段，实际 %r" % (key, n, row))
            if key == "ai":
                if row[1] not in ("数据中心", "工作站", "特供", "消费卡"):
                    raise SystemExit("未知类别 %r" % (row[1],))
                if row[6] not in d["brands"]:
                    raise SystemExit("ai/%s: 未知厂商 %r" % (row[0], row[6]))
            else:
                if row[1] not in d["platforms"]:
                    raise SystemExit("未知平台 %r" % (row[1],))
                if row[7] not in d["brands"]:
                    raise SystemExit("%s/%s: 未知厂商 %r" % (key, row[0], row[7]))
                if not isinstance(row[8], str) or not isinstance(row[9], str):
                    raise SystemExit("%s/%s: 标签与备注必须是字符串" % (key, row[0]))
    return d


def esc(s):
    return s.replace("\\", "\\\\").replace('"', '\\"')


def py_gpu(rows):
    body = "\n".join(
        '    ("%s", "%s", %d, %g, %d, %d, %d, "%s", "%s", "%s", "%s"),'
        % (esc(r[0]), r[1], r[2], r[3], r[4], r[5], r[6], r[7], esc(r[8]), esc(r[9]),
           esc(r[10]))
        for r in rows)
    return "GPU = [\n%s\n]" % body


def py_cpu(rows):
    body = "\n".join(
        '    ("%s", "%s", %d, %d, %d, %d, %d, "%s", "%s", "%s"),'
        % (esc(r[0]), r[1], r[2], r[3], r[4], r[5], r[6], r[7], esc(r[8]), esc(r[9]))
        for r in rows)
    return "CPU = [\n%s\n]" % body


def py_ai(rows):
    body = "\n".join(
        '    ("%s", "%s", %g, %d, %d, %d, "%s", "%s", "%s"),'
        % (esc(r[0]), r[1], r[2], r[3], r[4], r[5], r[6], esc(r[7]), esc(r[8]))
        for r in rows)
    return "AI = [\n%s\n]" % body


def py_src(rows):
    body = "\n".join(
        '    ("%s", "%s", "%s", "%s"),' % (esc(r[0]), esc(r[1]), esc(r[2]), esc(r[3]))
        for r in rows)
    return "SOURCES = [\n%s\n]" % body


def dart_gpu(rows):
    # Hw(name, plat, score, st, mt, vram, bw, cores, tdp, year, brand, tag, note)
    body = "\n".join(
        '  Hw("%s", "%s", %d, 0, 0, %g, %d, 0, %d, %d, "%s", "%s", "%s", "%s"),'
        % (esc(r[0]), r[1], r[2], r[3], r[4], r[5], r[6], r[7], esc(r[8]), esc(r[9]),
           esc(r[10]))
        for r in rows)
    return "const List<Hw> kGpu = [\n%s\n];" % body


def dart_cpu(rows):
    body = "\n".join(
        '  Hw("%s", "%s", %d, %d, %d, 0, 0, %d, %d, %d, "%s", "%s", "%s", ""),'
        % (esc(r[0]), r[1], r[3], r[3], r[2], r[4], r[5], r[6], r[7], esc(r[8]), esc(r[9]))
        for r in rows)
    return "const List<Hw> kCpu = [\n%s\n];" % body


def dart_ai(rows):
    body = "\n".join(
        '  AiHw("%s", "%s", %g, %d, %d, %d, "%s", "%s"),'
        % (esc(r[0]), r[1], r[2], r[3], r[4], r[5], r[6], esc(r[8]))
        for r in rows)
    return "const List<AiHw> kAi = [\n%s\n];" % body


def dart_src(rows):
    body = "\n".join(
        '  HwSrc("%s", "%s", "%s", "%s"),' % (esc(r[0]), esc(r[1]), esc(r[2]), esc(r[3]))
        for r in rows)
    return "const List<HwSrc> kSources = [\n%s\n];" % body


def patch(text, regex, repl, path, label):
    new, n = regex.subn(lambda m: repl, text)
    if n != 1:
        raise SystemExit("%s: 未找到 %s 内联表（找到 %d 处）" % (path, label, n))
    return new


def build():
    d = load_rows()
    py = read(PY_PATH)
    py = patch(py, PY_GPU, py_gpu(d["gpu"]), PY_PATH, "GPU")
    py = patch(py, PY_CPU, py_cpu(d["cpu"]), PY_PATH, "CPU")
    py = patch(py, PY_AI, py_ai(d["ai"]), PY_PATH, "AI")
    py = patch(py, PY_SRC, py_src(d["sources"]), PY_PATH, "SOURCES")

    dart = read(DART_PATH)
    dart = patch(dart, DART_GPU, dart_gpu(d["gpu"]), DART_PATH, "kGpu")
    dart = patch(dart, DART_CPU, dart_cpu(d["cpu"]), DART_PATH, "kCpu")
    dart = patch(dart, DART_AI, dart_ai(d["ai"]), DART_PATH, "kAi")
    dart = patch(dart, DART_SRC, dart_src(d["sources"]), DART_PATH, "kSources")
    return py, dart


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="只检查是否与 JSON 一致")
    args = ap.parse_args()

    py_new, dart_new = build()
    if args.check:
        bad = []
        if read(PY_PATH) != py_new:
            bad.append(os.path.relpath(PY_PATH, ROOT))
        if read(DART_PATH) != dart_new:
            bad.append(os.path.relpath(DART_PATH, ROOT))
        if bad:
            print("与 JSON 不一致：%s（跑一次 tools/sync_data.py 即可）" % ", ".join(bad))
            return 1
        print("一致：桌面与安卓内联表均与 data/hardware.json 同步")
        return 0

    write(PY_PATH, py_new)
    write(DART_PATH, dart_new)
    print("已写入 %s" % os.path.relpath(PY_PATH, ROOT))
    print("已写入 %s" % os.path.relpath(DART_PATH, ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
