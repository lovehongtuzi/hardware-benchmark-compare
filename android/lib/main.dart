// 硬件性能对照 · 手机版 v3.3
// 台式与笔记本同尺对比。
// 显卡：3DMark 跑分（Time Spy 显卡分）+ 显存 + 带宽 + 功耗。
// CPU ：单核成绩（PassMark Thread Rating）+ 多核成绩（PassMark CPU Mark）+ 核心数 + 功耗，
//       并拆成「单核榜」「多核榜」两张榜。
// v3.0 起取消「可信度 A/B/C」字段：分数一律取测试平台原始值，不再分级。
// 数据表 kGpu / kCpu / kAi 由 tools/sync_data.py 从 data/hardware.json 生成，请勿手工改动。
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

const kBlue = Color(0xFF2F6FED);
const kOrange = Color(0xFFE07B1A);

const Map<String, Color> kBrandColor = {
  "NVIDIA": Color(0xFF4D8C1F),
  "AMD": Color(0xFFC8102E),
  "Intel": Color(0xFF0A6CD6),
  "华为": Color(0xFF7A6A5F),
};

const Map<String, Color> kTagColor = {
  "常用至强": Color(0xFF2F7D5F),
  "中国特供": Color(0xFFC2703A),
  "老卡": Color(0xFF7B8698),
  "老卡·折算": Color(0xFFA0685A),
  "魔改": Color(0xFF8A5CD6),
  "早年": Color(0xFF7B8698),
  "核显": Color(0xFF7B8698),
};

const Map<String, Color> kTierColor = {
  "集显/偏低": Color(0xFF5B93F5),
  "入门": Color(0xFF3FAE8F),
  "中低": Color(0xFFD9A13A),
  "中端": Color(0xFFD4695C),
  "中高": Color(0xFF8A5CD6),
  "高端": Color(0xFFA8558F),
  "旗舰": Color(0xFFC04A8A),
};

const Map<String, Color> kAiKindColor = {
  "数据中心": Color(0xFF2F6FED),
  "工作站": Color(0xFF8A5CD6),
  "特供": Color(0xFFC2703A),
  "消费卡": Color(0xFF7B8698),
};

const List<int> kTierGpu = [0, 4000, 9000, 15000, 21000, 30000, 36000];
const List<int> kTierSt = [0, 1500, 2300, 3100, 4000, 4500, 4800];
const List<int> kTierMt = [0, 5000, 10000, 18000, 30000, 45000, 60000];
const List<String> kTierNames = [
  "集显/偏低", "入门", "中低", "中端", "中高", "高端", "旗舰"
];

/// 一条硬件记录。显卡用 score/vram/bw/tdp，CPU 用 st/mt/cores/tdp。
class Hw {
  final String name;
  final String plat; // 台式 / 笔记本
  final int score; // 显卡＝3DMark 分；CPU 行此处放单核分
  final int st; // 单核分
  final int mt; // 多核分
  final int vram; // 显存 GB，核显为 0
  final int bw; // 显存带宽 GB/s
  final int cores; // 核心数
  final int tdp; // 功耗 W
  final int year;
  final String brand;
  final String tag;
  final String note;
  const Hw(this.name, this.plat, this.score, this.st, this.mt, this.vram, this.bw,
      this.cores, this.tdp, this.year, this.brand, this.tag, this.note);

  bool get desktop => plat == "台式";
}

class AiHw {
  final String name;
  final String kind; // 数据中心 / 工作站 / 特供 / 消费卡
  final int tflops;
  final int vram;
  final int bw;
  final int year;
  final String brand;
  final String note;
  const AiHw(this.name, this.kind, this.tflops, this.vram, this.bw, this.year,
      this.brand, this.note);
}

/// 数据来源：站名 + 链接 + 用途 + 口径说明
class HwSrc {
  final String name;
  final String url;
  final String what;
  final String note;
  const HwSrc(this.name, this.url, this.what, this.note);
}

const List<Hw> kGpu = [
  Hw("RTX 5090", "台式", 49846, 0, 0, 32, 1792, 0, 575, 2025, "NVIDIA", "", ""),
  Hw("RTX 5090D", "台式", 48733, 0, 0, 32, 1792, 0, 575, 2025, "NVIDIA", "中国特供", "2025-01 中国特供版：AI TOPS 2375（原版 3352），显存仍 32GB/512bit，CUDA 21760 不变；游戏图形分接近原版"),
  Hw("RTX 5090D V2", "台式", 47786, 0, 0, 24, 1344, 0, 575, 2025, "NVIDIA", "中国特供", "2025-08 起的 D v2：显存 24GB/384bit/1344GB/s（原版 32GB/512bit/1792GB/s），AI TOPS 2375；CUDA 仍 21760，游戏分略降"),
  Hw("RTX 4090", "台式", 36823, 0, 0, 24, 1008, 0, 450, 2022, "NVIDIA", "", ""),
  Hw("RTX 4090D", "台式", 34736, 0, 0, 24, 1008, 0, 425, 2024, "NVIDIA", "中国特供", "中国特供：CUDA 14592（原版 16384），AI TOPS 1177（原版 1321），游戏图形分约低 5–8%"),
  Hw("RTX 5080", "台式", 32281, 0, 0, 16, 960, 0, 360, 2025, "NVIDIA", "", ""),
  Hw("RTX 4080", "台式", 28225, 0, 0, 16, 717, 0, 320, 2022, "NVIDIA", "", ""),
  Hw("RTX 5070 Ti", "台式", 27853, 0, 0, 16, 896, 0, 300, 2025, "NVIDIA", "", ""),
  Hw("RX 9070 XT", "台式", 30683, 0, 0, 16, 645, 0, 304, 2025, "AMD", "", "6idc 排序与本站相反（RX 9070 XT 26,817.0 / RX 7900 XTX 31,241.0），以 Time Spy 为准"),
  Hw("RX 7900 XTX", "台式", 31222, 0, 0, 24, 960, 0, 355, 2022, "AMD", "", "6idc 排序与本站相反（RX 9070 XT 26,817.0 / RX 7900 XTX 31,241.0），以 Time Spy 为准"),
  Hw("RTX 4070 Ti", "台式", 23159, 0, 0, 12, 504, 0, 285, 2023, "NVIDIA", "", ""),
  Hw("RX 9070", "台式", 26765, 0, 0, 16, 645, 0, 220, 2025, "AMD", "", ""),
  Hw("RTX 4070 Super", "台式", 21452, 0, 0, 12, 504, 0, 220, 2024, "NVIDIA", "", ""),
  Hw("RTX 3090", "台式", 20277, 0, 0, 24, 936, 0, 350, 2020, "NVIDIA", "", ""),
  Hw("RTX 5070", "台式", 22387, 0, 0, 12, 672, 0, 250, 2025, "NVIDIA", "", ""),
  Hw("RTX 5090 笔记本", "笔记本", 23952, 0, 0, 24, 896, 0, 175, 2025, "NVIDIA", "", "3DMark Time Spy Graphics 均值 23952（NotebookCheck 实测库）。"),
  Hw("RX 9070 GRE", "台式", 22357, 0, 0, 12, 432, 0, 220, 2025, "AMD", "", "6idc 排序与本站相反（RX 9070 GRE 22,714.0 / RX 7900 XT 29,023.0），以 Time Spy 为准"),
  Hw("RX 7900 XT", "台式", 27981, 0, 0, 20, 800, 0, 300, 2022, "AMD", "", "6idc 排序与本站相反（RX 9070 GRE 22,714.0 / RX 7900 XT 29,023.0），以 Time Spy 为准"),
  Hw("RX 6950 XT", "台式", 22358, 0, 0, 16, 576, 0, 335, 2022, "AMD", "", ""),
  Hw("RTX 4070", "台式", 18157, 0, 0, 12, 504, 0, 200, 2023, "NVIDIA", "", ""),
  Hw("RTX 3080 10G", "台式", 18676, 0, 0, 10, 760, 0, 320, 2020, "NVIDIA", "", ""),
  Hw("RTX 3080 20G 魔改", "台式", 16340, 0, 0, 10, 760, 0, 320, 2020, "NVIDIA", "魔改", "非公版魔改卡（20GB 显存），按同核心公版水平估值"),
  Hw("RX 6900 XT", "台式", 18528, 0, 0, 16, 512, 0, 300, 2020, "AMD", "", ""),
  Hw("RX 7900 GRE", "台式", 21335, 0, 0, 16, 576, 0, 260, 2024, "AMD", "", ""),
  Hw("RTX 4090 笔记本", "笔记本", 20950, 0, 0, 16, 576, 0, 120, 2023, "NVIDIA", "", "3DMark Time Spy Graphics 均值 20950（NotebookCheck 实测库）。"),
  Hw("RTX 5080 笔记本", "笔记本", 20727, 0, 0, 16, 896, 0, 130, 2025, "NVIDIA", "", "3DMark Time Spy Graphics 均值 20727（NotebookCheck 实测库）。"),
  Hw("RX 6800 XT", "台式", 17424, 0, 0, 16, 512, 0, 300, 2020, "AMD", "", ""),
  Hw("RTX 5060 Ti 16G", "台式", 16253, 0, 0, 16, 448, 0, 180, 2025, "NVIDIA", "", ""),
  Hw("RX 7800 XT", "台式", 20216, 0, 0, 16, 621, 0, 263, 2023, "AMD", "", ""),
  Hw("RTX 5060 Ti 8G", "台式", 16146, 0, 0, 8, 448, 0, 180, 2025, "NVIDIA", "", ""),
  Hw("RTX 5070 Ti 笔记本", "笔记本", 16656, 0, 0, 12, 672, 0, 115, 2025, "NVIDIA", "", "3DMark Time Spy Graphics 均值 16656（NotebookCheck 实测库）。"),
  Hw("RTX 4080 笔记本", "笔记本", 17764, 0, 0, 12, 432, 0, 110, 2023, "NVIDIA", "", "3DMark Time Spy Graphics 均值 17764（NotebookCheck 实测库）。"),
  Hw("RX 6800", "台式", 14893, 0, 0, 16, 512, 0, 250, 2020, "AMD", "", ""),
  Hw("RTX 3070", "台式", 13789, 0, 0, 8, 448, 0, 220, 2020, "NVIDIA", "", ""),
  Hw("RTX 4060 Ti 8G", "台式", 13595, 0, 0, 8, 288, 0, 160, 2023, "NVIDIA", "", ""),
  Hw("RTX 5060", "台式", 13853, 0, 0, 8, 448, 0, 145, 2025, "NVIDIA", "", ""),
  Hw("RX 7700 XT", "台式", 17081, 0, 0, 12, 432, 0, 245, 2023, "AMD", "", ""),
  Hw("RX 9060 XT 16G", "台式", 16213, 0, 0, 16, 322, 0, 160, 2025, "AMD", "", ""),
  Hw("RTX 5070 笔记本", "笔记本", 13283, 0, 0, 12, 672, 0, 100, 2025, "NVIDIA", "", "3DMark Time Spy Graphics 均值 13283（NotebookCheck 实测库）。"),
  Hw("RTX 3060 Ti", "台式", 11751, 0, 0, 8, 448, 0, 200, 2020, "NVIDIA", "", ""),
  Hw("RX 6750 XT", "台式", 13541, 0, 0, 12, 432, 0, 250, 2022, "AMD", "", ""),
  Hw("RTX 4070 笔记本", "笔记本", 11609, 0, 0, 8, 256, 0, 115, 2023, "NVIDIA", "", "3DMark Time Spy Graphics 均值 11609（NotebookCheck 实测库）。"),
  Hw("RX 9060", "台式", 0, 0, 0, 8, 322, 0, 150, 2025, "AMD", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("RTX 4060", "台式", 10644, 0, 0, 8, 288, 0, 115, 2023, "NVIDIA", "", ""),
  Hw("RX 6700 XT", "台式", 11897, 0, 0, 12, 384, 0, 230, 2021, "AMD", "", ""),
  Hw("RTX 5050", "台式", 10247, 0, 0, 8, 320, 0, 130, 2025, "NVIDIA", "", ""),
  Hw("RTX 5060 笔记本", "笔记本", 11674, 0, 0, 8, 448, 0, 130, 2025, "NVIDIA", "", "3DMark Time Spy Graphics 均值 11674（NotebookCheck 实测库）。"),
  Hw("RTX 3070 笔记本", "笔记本", 0, 0, 0, 8, 448, 0, 115, 2021, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("RX 6650 XT", "台式", 9973, 0, 0, 8, 280, 0, 176, 2022, "AMD", "", ""),
  Hw("GTX 1080 Ti", "台式", 9372, 0, 0, 11, 968, 0, 250, 2017, "NVIDIA", "", "3DMark Time Spy Graphics 均值 9372（NotebookCheck 实测库）。"),
  Hw("RTX 4060 笔记本 140W", "笔记本", 9943, 0, 0, 8, 256, 0, 115, 2023, "NVIDIA", "", "3DMark Time Spy Graphics 均值 9943（NotebookCheck 实测库）。"),
  Hw("RX 5700 XT", "台式", 8850, 0, 0, 8, 448, 0, 225, 2019, "AMD", "老卡", "RDNA1，驱动后期才稳定"),
  Hw("RTX 3060 12G", "台式", 8972, 0, 0, 12, 360, 0, 170, 2021, "NVIDIA", "", ""),
  Hw("RX 7600", "台式", 10923, 0, 0, 8, 288, 0, 165, 2023, "AMD", "", ""),
  Hw("RTX 2060", "台式", 7631, 0, 0, 6, 336, 0, 160, 2019, "NVIDIA", "", ""),
  Hw("RX 6600", "台式", 8003, 0, 0, 8, 224, 0, 132, 2021, "AMD", "", "3DMark Time Spy Graphics 均值 8003（NotebookCheck 实测库）。"),
  Hw("Arc B580", "台式", 14650, 0, 0, 12, 456, 0, 190, 2025, "Intel", "", "NotebookCheck 实测 14,650（Time Spy Graphics）"),
  Hw("RTX 3050 8G", "台式", 6367, 0, 0, 8, 224, 0, 130, 2022, "NVIDIA", "", ""),
  Hw("RTX 3060 笔记本 130W", "笔记本", 8057, 0, 0, 6, 288, 0, 80, 2021, "NVIDIA", "", "3DMark Time Spy Graphics 均值 8057（NotebookCheck 实测库）。"),
  Hw("RTX 5050 笔记本", "笔记本", 0, 0, 0, 8, 448, 0, 95, 2025, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("GTX 1080", "台式", 7485, 0, 0, 8, 640, 0, 180, 2016, "NVIDIA", "老卡", ""),
  Hw("GTX 1660 Super", "台式", 6053, 0, 0, 6, 336, 0, 125, 2019, "NVIDIA", "", ""),
  Hw("Arc B570", "台式", 12627, 0, 0, 10, 380, 0, 150, 2025, "Intel", "", "NotebookCheck 实测 12,627（Time Spy Graphics）"),
  Hw("RX Vega 64", "台式", 7044, 0, 0, 8, 968, 0, 295, 2017, "AMD", "", "3DMark Time Spy Graphics 均值 7044（NotebookCheck 实测库）。"),
  Hw("RTX 2060 笔记本", "笔记本", 6206, 0, 0, 6, 336, 0, 115, 2019, "NVIDIA", "", "3DMark Time Spy Graphics 均值 6206（NotebookCheck 实测库）。"),
  Hw("Arc A770 16G", "台式", 13850, 0, 0, 16, 512, 0, 225, 2022, "Intel", "", "NotebookCheck 均值 13,849（13,779–13,953，n=3）"),
  Hw("GTX 1070", "台式", 6383, 0, 0, 8, 256, 0, 150, 2016, "NVIDIA", "老卡", "矿卡重灾区，二手注意"),
  Hw("GTX 980 Ti", "台式", 5058, 0, 0, 6, 337, 0, 250, 2015, "NVIDIA", "", "3DMark Time Spy Graphics 均值 5058（NotebookCheck 实测库）。"),
  Hw("RX Vega 56", "台式", 0, 0, 0, 8, 819, 0, 210, 2017, "AMD", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("GTX 1660", "台式", 5449, 0, 0, 6, 192, 0, 120, 2019, "NVIDIA", "", ""),
  Hw("GTX 1660 Ti 笔记本", "笔记本", 5653, 0, 0, 6, 288, 0, 80, 2019, "NVIDIA", "", "3DMark Time Spy Graphics 均值 5653（NotebookCheck 实测库）。"),
  Hw("Arc A750", "台式", 12476, 0, 0, 8, 512, 0, 225, 2022, "Intel", "", "NotebookCheck 实测 12,476（Time Spy Graphics）"),
  Hw("RTX 3050 笔记本 95W", "笔记本", 0, 0, 0, 4, 176, 0, 65, 2021, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("核显 Radeon 8060S（Strix Halo）", "笔记本", 10970, 0, 0, 0, 0, 0, 55, 2025, "AMD", "", "3DMark Time Spy Graphics 均值 10970（NotebookCheck 实测库）。"),
  Hw("Arc A580", "台式", 10656, 0, 0, 8, 512, 0, 175, 2023, "Intel", "", "NotebookCheck 实测 10,656（Time Spy Graphics）"),
  Hw("GTX 980", "台式", 0, 0, 0, 4, 224, 0, 165, 2014, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("GTX 1650", "台式", 3699, 0, 0, 4, 51, 0, 75, 2019, "NVIDIA", "", "6idc 排序与本站相反（GTX 1650 7,875.0 / R9 390 8,874.0），以 Time Spy 为准"),
  Hw("R9 390", "台式", 0, 0, 0, 8, 320, 0, 275, 2015, "AMD", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("GTX 1060 6G", "台式", 4183, 0, 0, 6, 192, 0, 120, 2016, "NVIDIA", "", ""),
  Hw("RX 580 8G", "台式", 4480, 0, 0, 8, 256, 0, 185, 2017, "AMD", "老卡", "矿卡极多，二手价低"),
  Hw("GTX 1650 笔记本", "笔记本", 3430, 0, 0, 4, 1024, 0, 50, 2019, "NVIDIA", "", "3DMark Time Spy Graphics 均值 3430（NotebookCheck 实测库）。"),
  Hw("GTX 970", "台式", 3544, 0, 0, 4, 224, 0, 148, 2014, "NVIDIA", "", "3DMark Time Spy Graphics 均值 3544（NotebookCheck 实测库）。"),
  Hw("R9 290X", "台式", 4003, 0, 0, 4, 320, 0, 250, 2013, "AMD", "", "3DMark Time Spy Graphics 均值 4003（NotebookCheck 实测库）。"),
  Hw("RX 480 8G", "台式", 0, 0, 0, 8, 256, 0, 150, 2016, "AMD", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("GTX 1060 3G", "台式", 4183, 0, 0, 3, 192, 0, 120, 2016, "NVIDIA", "", ""),
  Hw("GTX 1060 6G 笔记本", "笔记本", 3601, 0, 0, 6, 192, 0, 80, 2017, "NVIDIA", "", "3DMark Time Spy Graphics 均值 3601（NotebookCheck 实测库）。"),
  Hw("GTX 780 Ti", "台式", 0, 0, 0, 3, 336, 0, 250, 2013, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("GTX 1050 Ti 4G", "台式", 2330, 0, 0, 4, 112, 0, 75, 2016, "NVIDIA", "", ""),
  Hw("GTX 1060 3G 笔记本", "笔记本", 0, 0, 0, 6, 192, 0, 80, 2017, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("Arc A380", "台式", 3915, 0, 0, 6, 186, 0, 75, 2022, "Intel", "", "NotebookCheck 实测 3,915（Sparkle A380 Elf）"),
  Hw("GTX 780", "台式", 0, 0, 0, 6, 288, 0, 250, 2013, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("核显 Radeon 890M", "笔记本", 3265, 0, 0, 0, 0, 0, 15, 2024, "AMD", "", "3DMark Time Spy Graphics 均值 3265（NotebookCheck 实测库）。"),
  Hw("GTX 770", "台式", 0, 0, 0, 4, 224, 0, 230, 2013, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("GTX 1050 Ti 笔记本", "笔记本", 0, 0, 0, 4, 112, 0, 75, 2017, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("GTX 1050 2G", "台式", 1820, 0, 0, 2, 112, 0, 75, 2016, "NVIDIA", "", ""),
  Hw("R9 280X", "台式", 2210, 0, 0, 3, 288, 0, 250, 2013, "AMD", "", "3DMark Time Spy Graphics 中位数 2210（NotebookCheck 实测库，样本少）。"),
  Hw("HD 7970 GHz", "台式", 0, 0, 0, 3, 288, 0, 250, 2012, "AMD", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("核显 Arc 140V", "笔记本", 3990, 0, 0, 0, 0, 0, 37, 2024, "Intel", "核显", "NotebookCheck 均值 3,992（28W 设定）；分数随内存频率与通道数浮动"),
  Hw("GTX 960 4G", "台式", 0, 0, 0, 4, 112, 0, 120, 2015, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("GTX 760", "台式", 0, 0, 0, 4, 192, 0, 170, 2013, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("GTX 1050 笔记本", "笔记本", 1672, 0, 0, 4, 112, 0, 75, 2017, "NVIDIA", "", "3DMark Time Spy Graphics 均值 1672（NotebookCheck 实测库）。"),
  Hw("核显 Radeon 780M", "笔记本", 2659, 0, 0, 0, 0, 0, 15, 2023, "AMD", "", "3DMark Time Spy Graphics 均值 2659（NotebookCheck 实测库）。"),
  Hw("GTX 680", "台式", 2068, 0, 0, 4, 192, 0, 195, 2012, "NVIDIA", "", "3DMark Time Spy Graphics 中位数 2068（NotebookCheck 实测库，样本少）。"),
  Hw("GTX 580", "台式", 0, 0, 0, 3, 770, 0, 244, 2010, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("核显 Arc 130V", "笔记本", 2666, 0, 0, 0, 0, 0, 37, 2024, "Intel", "核显", "NotebookCheck 均值 2,666（2,413–2,877，n=4）"),
  Hw("GTX 950", "台式", 0, 0, 0, 2, 106, 0, 90, 2015, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("GTX 670", "台式", 0, 0, 0, 4, 192, 0, 170, 2012, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("GTX 660 Ti", "台式", 0, 0, 0, 3, 144, 0, 150, 2012, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("GTX 570", "台式", 0, 0, 0, 2, 608, 0, 219, 2010, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("核显 Radeon 760M", "笔记本", 0, 0, 0, 0, 0, 0, 15, 2023, "AMD", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("HD 6970", "台式", 0, 0, 0, 2, 176, 0, 250, 2010, "AMD", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("GTX 750 Ti", "台式", 0, 0, 0, 4, 86, 0, 60, 2014, "NVIDIA", "待定", "待定：公开源查不到该型 3DMark Time Spy 原始分（NotebookCheck 该卡页无 Time Spy 区块、天梯榜未收录），按不自己折算的原则留空，找到实测再补。"),
  Hw("GTX 960M", "笔记本", 1148, 0, 0, 4, 80, 0, 75, 2015, "NVIDIA", "", "3DMark Time Spy Graphics 均值 1148（NotebookCheck 实测库）。"),
  Hw("GTX 950M", "笔记本", 971, 0, 0, 2, 32, 0, 75, 2015, "NVIDIA", "", "3DMark Time Spy Graphics 中位数 971（NotebookCheck 实测库，样本少）。"),
  Hw("MX150 25W", "笔记本", 995, 0, 0, 2, 48, 0, 25, 2017, "NVIDIA", "", "3DMark Time Spy Graphics 均值 995（NotebookCheck 实测库）。"),
  Hw("GT 1030", "台式", 1091, 0, 0, 2, 40, 0, 30, 2017, "NVIDIA", "", "3DMark Time Spy Graphics 均值 1091（NotebookCheck 实测库）。"),
  Hw("GT 940MX GDDR5", "笔记本", 577, 0, 0, 1, 40, 0, 23, 2016, "NVIDIA", "", "3DMark Time Spy Graphics 均值 577（NotebookCheck 实测库）。"),
  Hw("核显 Iris Xe 96EU", "笔记本", 1561, 0, 0, 0, 0, 0, 28, 2020, "Intel", "核显", "NotebookCheck 数据库均值 1,561（n=218）"),
  Hw("核显 UHD 620", "笔记本", 389, 0, 0, 0, 0, 0, 15, 2017, "Intel", "核显", "NotebookCheck 均值 389（299–797，n=88）"),
];

const List<Hw> kCpu = [
  Hw("R9-9950X3D", "台式", 4737, 4737, 70128, 0, 0, 16, 170, 2025, "AMD", "", "Zen5 双 CCD + 3D V-Cache，游戏与多核双修；功耗高，需好散热"),
  Hw("酷睿 Ultra 9 285K", "台式", 5088, 5088, 67230, 0, 0, 24, 250, 2024, "Intel", "", "Arrow Lake 旗舰，多核退步、能效提升；需 Z890 平台"),
  Hw("R9-9950X", "台式", 4736, 4736, 66018, 0, 0, 16, 170, 2024, "AMD", "", "Zen5 16 核 32 线程，14700K 级多核的换代；AM5 平台"),
  Hw("R9-7950X", "台式", 4265, 4265, 62455, 0, 0, 16, 170, 2022, "AMD", "", "Zen4 16 核，二手性价比高；注意 DDR5 与散热"),
  Hw("酷睿 Ultra 7 265K", "台式", 4907, 4907, 58840, 0, 0, 20, 125, 2024, "Intel", "", "Arrow Lake 20 核，游戏略逊 14 代 i7，能效更好"),
  Hw("i9-14900K", "台式", 4696, 4696, 58653, 0, 0, 24, 125, 2023, "Intel", "", "14 代旗舰，频率高、功耗大；需 360 水冷，注意缩肛风险"),
  Hw("i9-13900K", "台式", 4607, 4607, 58562, 0, 0, 24, 125, 2022, "Intel", "", "13 代旗舰，与 14900K 差距很小，二手更便宜"),
  Hw("R9-9955HX", "笔记本", 4445, 4445, 57413, 0, 0, 16, 55, 2025, "AMD", "", "笔记本 Zen5 16 核，HX 平台功耗墙决定实际成绩"),
  Hw("酷睿 Ultra 9 275HX", "笔记本", 4733, 4733, 56436, 0, 0, 24, 55, 2025, "Intel", "", "笔记本 Arrow Lake-HX 旗舰，受整机功耗限制"),
  Hw("R9-9900X", "台式", 4673, 4673, 54635, 0, 0, 12, 120, 2024, "AMD", "", "Zen5 12 核，游戏略逊 X3D，多核够用"),
  Hw("R9-7945HX", "笔记本", 4042, 4042, 54573, 0, 0, 16, 55, 2023, "AMD", "", "笔记本 Zen4 16 核，接近台式 7900X 的多核"),
  Hw("酷睿 Ultra 7 255HX", "笔记本", 4614, 4614, 49325, 0, 0, 20, 55, 2025, "Intel", "", "笔记本 HX 20 核，长时间负载会掉频"),
  Hw("i7-13700K", "台式", 4332, 4332, 45863, 0, 0, 16, 125, 2022, "Intel", "", "13 代 16 核，中高端全能；功耗偏高"),
  Hw("酷睿 Ultra 5 245K", "台式", 4700, 4700, 43506, 0, 0, 14, 125, 2024, "Intel", "", "Arrow Lake 14 核，游戏不如 13600K，能效更好"),
  Hw("R7-9800X3D", "台式", 4429, 4429, 39993, 0, 0, 8, 120, 2024, "AMD", "", "游戏最强档（Zen5 + 3D 缓存），生产力一般"),
  Hw("i5-14600K", "台式", 4272, 4272, 38691, 0, 0, 14, 125, 2023, "Intel", "", "14 代甜点，游戏/生产力均衡；需注意功耗与散热"),
  Hw("R7-9700X", "台式", 4655, 4655, 37161, 0, 0, 8, 65, 2024, "AMD", "", "Zen5 8 核，65W 能效好；游戏看 X3D"),
  Hw("锐龙 AI 9 HX 370", "笔记本", 3974, 3974, 35171, 0, 0, 12, 28, 2024, "AMD", "", "Zen5 12 核 + 强核显，轻薄本多核强"),
  Hw("i7-12700K", "台式", 4012, 4012, 34389, 0, 0, 12, 190, 2021, "Intel", "", "12 代 12 核，二手甜点；DDR4 平台便宜"),
  Hw("R7-7800X3D", "台式", 3759, 3759, 34291, 0, 0, 8, 120, 2023, "AMD", "", "游戏神 U，纯游戏首选；多核偏弱"),
  Hw("酷睿 Ultra 9 285H", "笔记本", 4497, 4497, 33746, 0, 0, 16, 45, 2025, "Intel", "", "Arrow Lake-H 轻薄本旗舰，受 45W 功耗限制"),
  Hw("i7-13700HX", "笔记本", 3817, 3817, 32575, 0, 0, 16, 55, 2023, "Intel", "", "笔记本 16 核，接近台式 13700 的 80%"),
  Hw("酷睿 Ultra 7 255H", "笔记本", 4414, 4414, 30520, 0, 0, 16, 28, 2025, "Intel", "", "轻薄本 16 核，长时间负载掉频明显"),
  Hw("R5-9600X", "台式", 4569, 4569, 30007, 0, 0, 6, 65, 2024, "AMD", "", "Zen5 6 核，游戏性价比高"),
  Hw("锐龙 AI 9 365", "笔记本", 3848, 3848, 29567, 0, 0, 10, 28, 2024, "AMD", "", "Zen5 10 核轻薄本，多核优于 U 系列"),
  Hw("R7-5800X3D", "台式", 3234, 3234, 28304, 0, 0, 8, 105, 2022, "AMD", "", "AM4 末代游戏神 U，老平台升级首选"),
  Hw("R5-7600", "台式", 3909, 3909, 27040, 0, 0, 6, 65, 2023, "AMD", "", "Zen4 6 核入门，AM5 起步选择"),
  Hw("R5-7500F", "台式", 3841, 3841, 26828, 0, 0, 6, 65, 2023, "AMD", "", "无核显版 7600，性价比高，需独显"),
  Hw("R7-5700X3D", "台式", 2969, 2969, 26312, 0, 0, 8, 105, 2024, "AMD", "", "AM4 游戏升级件，性价比高"),
  Hw("i5-14400F", "台式", 3722, 3722, 25760, 0, 0, 10, 148, 2024, "Intel", "", "14 代 10 核入门，配中端显卡不瓶颈"),
  Hw("i7-12700H", "笔记本", 3532, 3532, 25575, 0, 0, 14, 45, 2022, "Intel", "", "笔记本 12 代 14 核，主流游戏本主力"),
  Hw("至强 E5-2699 v4", "台式", 1968, 1968, 25039, 0, 0, 22, 145, 2016, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("i7-13620H", "笔记本", 3586, 3586, 24152, 0, 0, 10, 45, 2023, "Intel", "", "笔记本 13 代 10 核，性价比游戏本常见"),
  Hw("i5-13400", "台式", 3541, 3541, 23734, 0, 0, 10, 154, 2023, "Intel", "", "13 代 10 核，办公 + 轻度游戏够用"),
  Hw("R7-6800H", "笔记本", 3209, 3209, 23043, 0, 0, 8, 45, 2022, "AMD", "", "笔记本 Zen3+，核显可低画质游戏"),
  Hw("至强 E5-2698 v4", "台式", 2040, 2040, 22837, 0, 0, 20, 135, 2016, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("R7-3700X", "台式", 2656, 2656, 22453, 0, 0, 8, 65, 2019, "AMD", "", "Zen2 八核，AM4 平台常青"),
  Hw("R5-5600", "台式", 3257, 3257, 21541, 0, 0, 6, 65, 2022, "AMD", "", "AM4 甜点，二手整机常见"),
  Hw("至强 W-2155", "台式", 2584, 2584, 21063, 0, 0, 10, 140, 2017, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("R7-5800H", "笔记本", 3019, 3019, 20772, 0, 0, 8, 45, 2021, "AMD", "", "笔记本 Zen3 8 核，上一代主流"),
  Hw("i7-11800H", "笔记本", 3042, 3042, 19989, 0, 0, 8, 45, 2021, "Intel", "", "笔记本 11 代 8 核，功耗高、发热大"),
  Hw("酷睿 Ultra 9 288V", "笔记本", 4326, 4326, 19720, 0, 0, 8, 30, 2024, "Intel", "", "Lunar Lake 旗舰，能效极好但多核一般"),
  Hw("至强 E5-2690 v4", "台式", 2072, 2072, 19307, 0, 0, 14, 135, 2016, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("酷睿 Ultra 7 258V", "笔记本", 4047, 4047, 19145, 0, 0, 8, 17, 2024, "Intel", "", "Lunar Lake 轻薄本，续航优先"),
  Hw("i5-12400", "台式", 3456, 3456, 18749, 0, 0, 6, 65, 2022, "Intel", "", "12 代 6 核，办公主力；带核显可无独显"),
  Hw("至强 E5-2697 v3", "台式", 1965, 1965, 18185, 0, 0, 14, 145, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("至强 W-2145", "台式", 2584, 2584, 17997, 0, 0, 8, 140, 2017, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("至强 E5-2683 v4", "台式", 1713, 1713, 17591, 0, 0, 16, 120, 2016, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("至强 E-2288G", "台式", 2891, 2891, 17446, 0, 0, 8, 95, 2019, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("至强 E5-2680 v4", "台式", 1936, 1936, 17372, 0, 0, 14, 120, 2016, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("至强 E5-2660 v4", "台式", 1807, 1807, 15687, 0, 0, 14, 105, 2016, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("至强 E5-2680 v3", "台式", 1799, 1799, 14909, 0, 0, 12, 120, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("锐龙 7 1700", "台式", 1999, 1999, 14798, 0, 0, 8, 65, 2017, "AMD", "早年", "Zen 八核十六线程"),
  Hw("i7-10875H", "笔记本", 2707, 2707, 14618, 0, 0, 8, 45, 2020, "Intel", "", "笔记本 10 代 8 核，老游戏本"),
  Hw("i7-9700K", "台式", 2864, 2864, 14409, 0, 0, 8, 95, 2018, "Intel", "", "8 核 8 线程，无超线程"),
  Hw("至强 E-2176G", "台式", 2705, 2705, 13580, 0, 0, 6, 80, 2018, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("i7-8700K", "台式", 2720, 2720, 13577, 0, 0, 6, 95, 2017, "Intel", "早年", "6 核 12 线程"),
  Hw("至强 E5-2670 v3", "台式", 1690, 1690, 13497, 0, 0, 12, 120, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("至强 E5-2650 v4", "台式", 1684, 1684, 13316, 0, 0, 12, 105, 2016, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("锐龙 5 2600", "台式", 2239, 2239, 13158, 0, 0, 6, 65, 2018, "AMD", "早年", "Zen+ 六核"),
  Hw("至强 E5-2660 v3", "台式", 1803, 1803, 13064, 0, 0, 10, 105, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("R5-5500U", "笔记本", 2417, 2417, 12822, 0, 0, 6, 15, 2021, "AMD", "", "轻薄本 Zen2，多核弱于标压"),
  Hw("至强 E5-2680 v2", "台式", 1789, 1789, 12641, 0, 0, 10, 115, 2013, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("至强 E5-2667 v3", "台式", 2007, 2007, 12523, 0, 0, 8, 135, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("锐龙 5 1600", "台式", 2065, 2065, 12270, 0, 0, 6, 65, 2017, "AMD", "早年", "Zen 六核十二线程"),
  Hw("i5-10400F", "台式", 2540, 2540, 12114, 0, 0, 6, 65, 2020, "Intel", "", "10 代 6 核入门，二手整机便宜"),
  Hw("至强 E5-2650 v3", "台式", 1639, 1639, 11701, 0, 0, 10, 105, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("至强 E5-2670 v2", "台式", 1631, 1631, 11376, 0, 0, 10, 115, 2013, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("至强 E5-2640 v3", "台式", 1877, 1877, 11042, 0, 0, 8, 90, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("R5-4500U", "笔记本", 2411, 2411, 10758, 0, 0, 6, 15, 2020, "AMD", "", "轻薄本 Zen2 6 核，办公够用"),
  Hw("至强 E5-2630 v3", "台式", 1747, 1747, 10301, 0, 0, 8, 85, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("i7-5820K", "台式", 1986, 1986, 9816, 0, 0, 6, 140, 2014, "Intel", "早年", "X99 六核十二线程，需 DDR4 四通道"),
  Hw("i7-8750H", "笔记本", 2275, 2275, 9793, 0, 0, 6, 45, 2018, "Intel", "", "笔记本 8 代 6 核，老游戏本仍可用"),
  Hw("i5-9400F", "台式", 2428, 2428, 9456, 0, 0, 6, 65, 2019, "Intel", "", "6 核 6 线程，无核显"),
  Hw("至强 E5-2620 v4", "台式", 1641, 1641, 9295, 0, 0, 8, 85, 2016, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("i5-8400", "台式", 2370, 2370, 9222, 0, 0, 6, 65, 2017, "Intel", "早年", "6 核 6 线程，办公/轻度游戏常见"),
  Hw("i7-6700K", "台式", 2499, 2499, 8925, 0, 0, 4, 95, 2015, "Intel", "早年", "6 代旗舰"),
  Hw("i5-10300H", "笔记本", 2536, 2536, 8257, 0, 0, 4, 45, 2020, "Intel", "", "笔记本 10 代 4 核，入门游戏本"),
  Hw("i7-4790K", "台式", 2466, 2466, 8062, 0, 0, 4, 88, 2014, "Intel", "早年", "4 代高频旗舰，二手常见"),
  Hw("至强 E3-1245 v5", "台式", 2232, 2232, 8031, 0, 0, 4, 80, 2015, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("至强 E5-2620 v3", "台式", 1687, 1687, 7770, 0, 0, 6, 85, 2014, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("i7-7820HK", "笔记本", 2112, 2112, 7412, 0, 0, 4, 45, 2017, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
  Hw("i5-8300H", "笔记本", 2252, 2252, 7382, 0, 0, 4, 45, 2018, "Intel", "", "笔记本 8 代 4 核 8 线程，老机器"),
  Hw("至强 E3-1270 v3", "台式", 2189, 2189, 7255, 0, 0, 4, 80, 2013, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("i7-4770K", "台式", 2157, 2157, 7137, 0, 0, 4, 84, 2013, "Intel", "早年", "4 代旗舰"),
  Hw("至强 E3-1240 v3", "台式", 2145, 2145, 7020, 0, 0, 4, 80, 2013, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("i7-7700HQ", "笔记本", 2045, 2045, 6879, 0, 0, 4, 45, 2017, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
  Hw("至强 E3-1230 v3", "台式", 2081, 2081, 6834, 0, 0, 4, 80, 2013, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("i7-6820HQ", "笔记本", 1931, 1931, 6749, 0, 0, 4, 45, 2015, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
  Hw("i7-6700HQ", "笔记本", 1913, 1913, 6525, 0, 0, 4, 45, 2015, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
  Hw("i7-3770K", "台式", 2072, 2072, 6486, 0, 0, 4, 77, 2012, "Intel", "早年", "3 代旗舰四核八线程"),
  Hw("i5-6600K", "台式", 2315, 2315, 6302, 0, 0, 4, 91, 2015, "Intel", "早年", "6 代可超频四核"),
  Hw("锐龙 3 1200", "台式", 1924, 1924, 6260, 0, 0, 4, 65, 2017, "AMD", "早年", "Zen 入门四核"),
  Hw("至强 E3-1230 v2", "台式", 1983, 1983, 6190, 0, 0, 4, 69, 2012, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("FX-8350", "台式", 1582, 1582, 6090, 0, 0, 8, 125, 2012, "AMD", "早年", "推土机八核，功耗高"),
  Hw("i3-8100", "台式", 2202, 2202, 6084, 0, 0, 4, 65, 2017, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
  Hw("至强 E3-1225 v5", "台式", 2104, 2104, 5948, 0, 0, 4, 80, 2015, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("i5-8250U", "笔记本", 1883, 1883, 5808, 0, 0, 4, 15, 2017, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
  Hw("至强 E3-1220 v5", "台式", 2055, 2055, 5756, 0, 0, 4, 80, 2015, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("i7-4720HQ", "笔记本", 1857, 1857, 5731, 0, 0, 4, 47, 2015, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
  Hw("i5-4690K", "台式", 2194, 2194, 5699, 0, 0, 4, 88, 2014, "Intel", "早年", "4 代可超频四核"),
  Hw("至强 E3-1225 v6", "台式", 2072, 2072, 5623, 0, 0, 4, 73, 2017, "Intel", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）"),
  Hw("i7-2600K", "台式", 1741, 1741, 5485, 0, 0, 4, 95, 2011, "Intel", "早年", "2 代经典八线程"),
  Hw("i5-4570", "台式", 2033, 2033, 5239, 0, 0, 4, 84, 2013, "Intel", "早年", "4 代酷睿四核"),
  Hw("i5-7300HQ", "笔记本", 1948, 1948, 5080, 0, 0, 4, 45, 2017, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
  Hw("i5-3570K", "台式", 2046, 2046, 4970, 0, 0, 4, 77, 2012, "Intel", "早年", "3 代酷睿四核"),
  Hw("i5-4460", "台式", 1903, 1903, 4913, 0, 0, 4, 84, 2014, "Intel", "早年", "4 代酷睿四核"),
  Hw("i5-6300HQ", "笔记本", 1787, 1787, 4686, 0, 0, 4, 45, 2015, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
  Hw("i3-7100", "台式", 2281, 2281, 4310, 0, 0, 2, 51, 2017, "Intel", "早年", "7 代酷睿双核"),
  Hw("FX-6300", "台式", 1485, 1485, 4221, 0, 0, 6, 95, 2012, "AMD", "早年", "推土机六核，单核很弱"),
  Hw("i5-2500K", "台式", 1698, 1698, 4136, 0, 0, 4, 95, 2011, "Intel", "早年", "2 代经典超频四核"),
  Hw("i3-6100", "台式", 2165, 2165, 4120, 0, 0, 2, 51, 2015, "Intel", "早年", "6 代酷睿双核"),
  Hw("i5-2400", "台式", 1577, 1577, 3873, 0, 0, 4, 95, 2011, "Intel", "早年", "2 代酷睿四核"),
  Hw("奔腾 G5400", "台式", 2193, 2193, 3743, 0, 0, 2, 54, 2018, "Intel", "", "6idc/PassMark 未收录，按相邻档位换算估算"),
  Hw("奔腾 G4560", "台式", 2093, 2093, 3538, 0, 0, 2, 54, 2017, "Intel", "早年", "双核四线程，当年性价比神 U"),
  Hw("A10-7870K", "台式", 1537, 1537, 3501, 0, 0, 4, 95, 2015, "AMD", "早年", "APU 四核，核显占优"),
  Hw("i5-7200U", "笔记本", 1731, 1731, 3369, 0, 0, 2, 15, 2016, "Intel", "早年", "早年平台，仅作量级参考（DDR3 时代）"),
  Hw("i3-4130", "台式", 1883, 1883, 3332, 0, 0, 2, 54, 2013, "Intel", "早年", "4 代酷睿双核"),
  Hw("i7-920", "台式", 1214, 1214, 2862, 0, 0, 4, 130, 2008, "Intel", "早年", "1 代酷睿四核八线程（Nehalem），三通道内存"),
  Hw("i5-750", "台式", 1226, 1226, 2541, 0, 0, 4, 95, 2009, "Intel", "早年", "1 代酷睿四核（Lynnfield），无超线程"),
  Hw("i3-3220", "台式", 1722, 1722, 2276, 0, 0, 2, 55, 2012, "Intel", "早年", "3 代酷睿双核"),
  Hw("速龙 II X4 640", "台式", 1224, 1224, 2115, 0, 0, 4, 95, 2010, "AMD", "早年", "AM3 平台四核，仅作量级参考"),
  Hw("i3-2100", "台式", 1412, 1412, 1856, 0, 0, 2, 65, 2011, "Intel", "早年", "2 代酷睿双核"),
  Hw("赛扬 G1840", "台式", 1580, 1580, 1780, 0, 0, 2, 53, 2014, "Intel", "早年", "入门双核，仅作量级参考"),
  Hw("i3-530", "台式", 1166, 1166, 1512, 0, 0, 2, 73, 2010, "Intel", "早年", "1 代酷睿双核，仅作量级参考"),
];

const List<AiHw> kAi = [
  AiHw("Tesla V100 32G SXM2", "数据中心", 125, 32, 900, 2017, "NVIDIA", "Volta；FP16 张量密集，无 BF16"),
  AiHw("A100 40G SXM", "数据中心", 312, 40, 1555, 2020, "NVIDIA", "Ampere；BF16 密集算力"),
  AiHw("A100 80G SXM", "数据中心", 312, 80, 2039, 2020, "NVIDIA", "Ampere 大显存版"),
  AiHw("A800 80G", "特供", 312, 80, 2039, 2021, "NVIDIA", "中国特供：算力同 A100 80G，NVLink 600→400GB/s"),
  AiHw("H100 PCIe", "数据中心", 756, 80, 2039, 2022, "NVIDIA", "PCIe 版，算力约 SXM 的 76%"),
  AiHw("H100 SXM5", "数据中心", 989, 80, 3350, 2022, "NVIDIA", "Hopper 旗舰，NVLink 900GB/s"),
  AiHw("H800 SXM", "特供", 989, 80, 3350, 2023, "NVIDIA", "中国特供：算力同 H100 SXM，NVLink 砍到 400GB/s"),
  AiHw("H200 SXM", "数据中心", 989, 141, 4800, 2024, "NVIDIA", "HBM3e，141GB/4.8TB/s"),
  AiHw("H20", "特供", 148, 96, 4000, 2024, "NVIDIA", "中国特供：算力仅约 H100 SXM 的 15%，但 96GB/4TB/s 适合大模型推理"),
  AiHw("B200 SXM", "数据中心", 2250, 192, 8000, 2024, "NVIDIA", "Blackwell；BF16 密集约 2.25 PFLOPS"),
  AiHw("L4", "数据中心", 121, 24, 300, 2023, "NVIDIA", "72W 低功耗推理卡"),
  AiHw("L40S", "数据中心", 366, 48, 864, 2023, "NVIDIA", "无 NVLink，推理+图形两用"),
  AiHw("RTX A4000", "工作站", 153, 16, 448, 2021, "NVIDIA", "Ampere 单槽工作站卡"),
  AiHw("RTX A5000", "工作站", 222, 24, 768, 2021, "NVIDIA", "Ampere 24G"),
  AiHw("RTX A6000", "工作站", 310, 48, 768, 2020, "NVIDIA", "二手 48G 工作站卡，本地跑模型常见"),
  AiHw("RTX 6000 Ada", "工作站", 363, 48, 960, 2022, "NVIDIA", "Ada 48G，FP16 张量密集"),
  AiHw("RTX PRO 6000 Blackwell", "工作站", 2000, 96, 1792, 2025, "NVIDIA", "96GB 工作站旗舰；密集算力官方未单列，取估值"),
  AiHw("RTX 5090", "消费卡", 419, 32, 1792, 2025, "NVIDIA", "非专业卡，单卡本地跑模型常用；列此便于与专业卡对比"),
  AiHw("RTX 5090D", "特供", 297, 32, 1792, 2025, "NVIDIA", "中国特供：BF16 419→297 TFLOPS，显存仍 32GB"),
  AiHw("RTX 5090D V2", "特供", 297, 24, 1344, 2025, "NVIDIA", "中国特供：显存降到 24GB、带宽 1344GB/s，AI 能力进一步受限"),
  AiHw("Radeon Instinct MI210", "数据中心", 181, 64, 1638, 2022, "AMD", "AMD CDNA2，ROCm 生态"),
  AiHw("MI300X", "数据中心", 1300, 192, 5300, 2023, "AMD", "192GB HBM3，大模型推理显存优势明显"),
  AiHw("Gaudi 3", "数据中心", 1835, 128, 3700, 2024, "Intel", "Habana 架构，非 CUDA 生态"),
  AiHw("昇腾 910B", "数据中心", 376, 64, 1600, 2023, "华为", "国产算力卡（CANN 软件栈）；参数以厂商口径为准，取估值"),
];

const List<HwSrc> kSources = [
  HwSrc("天梯排行榜 · CPU 榜", "https://rank.6idc.com/cpu/", "多核分 / 单核分 / 核心数 / TDP，5,389 款", "本表 CPU 四列的主来源，全表逐款按该站当前数值录入；它的多核分即 PassMark CPU Mark 口径"),
  HwSrc("PassMark 官方 CPU 库", "https://www.cpubenchmark.net/high_end_cpus.html", "CPU Mark 官方值", "交叉核对用。9950X3D、Ultra 9 285K 该站暂无条目，改用官方值 70,128 / 67,230"),
  HwSrc("NotebookCheck · GPU 数据库", "https://www.notebookcheck.net/GPU-Benchmarks.100.0.html", "3DMark Time Spy Graphics 实测均值（含样本数与 min/max）", "Intel 显卡全部 10 行按此站实测重录；也是本表唯一能逐款给出样本数的 GPU 实测源"),
  HwSrc("PassMark 官方单线程榜", "https://www.cpubenchmark.net/singleThread.html", "CPU 单线程分（Thread Rating）", "单核列口径；与 6idc 单核列互差多在 1% 内，超过 5% 的以官方为准"),
  HwSrc("榜单革命 · 桌面显卡天梯榜", "https://www.chiptier.com/gpu/", "3DMark TimeSpy 显卡分（83 款桌面卡，2026-11-09）", "v3.2 起桌面 NVIDIA/AMD 全部 57 行按此站实测重录；此前用 0.76 统一系数换算，已废弃"),
  HwSrc("天梯排行榜 · 显卡榜", "https://rank.6idc.com/gpu/", "显存 / 位宽 / 频率 / TDP 规格，2,836 款", "显卡四列规格的来源；其 3DMark Steel Nomad 用于交叉核对本表 Time Spy 排序"),
  HwSrc("3DMark 官方结果库", "https://www.3dmark.com/", "Time Spy 显卡分", "本表显卡跑分口径（固定同一测试项，老卡新卡同尺）"),
  HwSrc("TechPowerUp GPU 数据库", "https://www.techpowerup.com/gpu-specs/", "官方显存位宽 / 等效速率 / TDP", "带宽按「位宽÷8×等效速率」算，笔记本与特供版逐款用这里校正"),
  HwSrc("NVIDIA / AMD / Intel 官方规格", "https://www.nvidia.cn/geforce/graphics-cards/", "官方标称显存、功耗", "5090D / 5090D V2 / 4090D 等特供阉割版按官方规格核对"),
  HwSrc("华为昇腾", "https://www.hiascend.com/", "昇腾 910B 等国产卡参数", "国产卡无统一公开基准，按厂商口径取标称值"),
];

int tierIndex(List<int> th, int score) {
  var idx = 0;
  for (var i = 0; i < th.length; i++) {
    if (score >= th[i]) idx = i;
  }
  return idx;
}

/// [kind] = gpu / cpu_st / cpu_mt
String tierOf(String kind, int score) {
  final th = kind == "gpu" ? kTierGpu : (kind == "cpu_st" ? kTierSt : kTierMt);
  return kTierNames[tierIndex(th, score)];
}

class HwApp extends StatelessWidget {
  const HwApp({super.key});
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: "硬件性能对照",
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        colorScheme: ColorScheme.fromSeed(seedColor: kBlue),
        scaffoldBackgroundColor: const Color(0xFFEEF1F5),
        fontFamily: "PingFang SC",
      ),
      home: const HomePage(),
    );
  }
}

void main() => runApp(const HwApp());

class HomePage extends StatefulWidget {
  const HomePage({super.key});
  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  int tab = 0; // 0 显卡 / 1 CPU 单核榜 / 2 CPU 多核榜 / 3 AI 卡 / 4 来源
  String filter = "all"; // all / 台式 / 笔记本
  String brand = "all";
  String query = "";
  int sort = 0; // 0 成绩高→低 / 1 成绩低→高 / 2 年份新→旧 / 3 功耗低→高
  final List<String> selected = [];

  bool get isAi => tab == 3;
  bool get isSrc => tab == 4;
  bool get isCpu => tab == 1 || tab == 2;

  String get kind => tab == 0 ? "gpu" : (tab == 1 ? "cpu_st" : "cpu_mt");

  List<Hw> get data {
    if (tab == 0) return kGpu;
    if (isCpu) return kCpu;
    return const [];
  }

  int mainScore(Hw h) => tab == 0 ? h.score : (tab == 1 ? h.st : h.mt);

  int get maxScore {
    var m = 1;
    for (final h in data) {
      final v = mainScore(h);
      if (v > m) m = v;
    }
    return m;
  }

  int get maxTflops => kAi.map((e) => e.tflops).reduce((a, b) => a > b ? a : b);

  List<String> get brands {
    final s = (isAi ? kAi.map((e) => e.brand) : data.map((e) => e.brand))
        .toSet()
        .toList()
      ..sort();
    return ["all", ...s];
  }

  List<AiHw> get aiRows {
    final q = query.trim().toLowerCase();
    final out = kAi.where((e) {
      if (brand != "all" && e.brand != brand) return false;
      if (q.isNotEmpty &&
          !e.name.toLowerCase().contains(q) &&
          !e.kind.contains(query.trim())) return false;
      return true;
    }).toList();
    out.sort((a, b) => sort == 1
        ? a.tflops.compareTo(b.tflops)
        : (sort == 2 ? b.year.compareTo(a.year) : b.tflops.compareTo(a.tflops)));
    return out;
  }

  List<Hw> get rows {
    final q = query.trim().toLowerCase();
    final out = data.where((e) {
      if (filter == "台式" && !e.desktop) return false;
      if (filter == "笔记本" && e.desktop) return false;
      if (brand != "all" && e.brand != brand) return false;
      if (q.isNotEmpty &&
          !e.name.toLowerCase().contains(q) &&
          !e.brand.toLowerCase().contains(q) &&
          !e.tag.contains(query.trim())) return false;
      return true;
    }).toList();
    if (sort == 1) {
      out.sort((a, b) => mainScore(a).compareTo(mainScore(b)));
    } else if (sort == 2) {
      out.sort((a, b) {
        final c = b.year.compareTo(a.year);
        return c != 0 ? c : mainScore(b).compareTo(mainScore(a));
      });
    } else if (sort == 3) {
      out.sort((a, b) {
        final c = a.tdp.compareTo(b.tdp);
        return c != 0 ? c : mainScore(b).compareTo(mainScore(a));
      });
    } else {
      out.sort((a, b) => mainScore(b).compareTo(mainScore(a)));
    }
    return out;
  }

  void switchTab(int t) {
    setState(() {
      tab = t;
      brand = "all";
      filter = "all";
      selected.clear();
    });
  }

  void tap(Hw h) {
    setState(() {
      if (selected.contains(h.name)) {
        selected.remove(h.name);
      } else {
        selected.add(h.name);
        if (selected.length > 4) selected.removeAt(0);
      }
    });
  }

  List<Hw> get picked =>
      data.where((e) => selected.contains(e.name)).toList();

  @override
  Widget build(BuildContext context) {
    final list = rows;
    final aiList = isAi ? aiRows : const <AiHw>[];
    return Scaffold(
      appBar: AppBar(
        title: const Text("硬件性能对照",
            style: TextStyle(fontWeight: FontWeight.w800)),
        backgroundColor: const Color(0xFFEEF1F5),
        elevation: 0,
        actions: const [
          Padding(
            padding: EdgeInsets.only(right: 14),
            child: Center(
              child: Text("v3.1",
                  style: TextStyle(fontSize: 12, color: Colors.black38)),
            ),
          ),
        ],
      ),
      body: SafeArea(
        child: Column(
          children: [
            Padding(
              padding: const EdgeInsets.fromLTRB(14, 2, 14, 8),
              child: Align(
                alignment: Alignment.centerLeft,
                child: Text(
                    isSrc
                        ? "每列数据取自哪个站、口径是什么 · 长按链接可复制"
                        : (isAi
                            ? "AI 算力卡按 BF16 密集算力比，另列显存与带宽"
                            : (tab == 0
                                ? "3DMark 跑分 + 显存 + 带宽 + 功耗 · 点按最多 4 项看倍数"
                                : (tab == 1
                                    ? "CPU 单核榜：单核成绩排序，附多核、核心数、功耗"
                                    : "CPU 多核榜：多核成绩排序，附单核、核心数、功耗"))),
                    style: const TextStyle(fontSize: 12, color: Colors.black54)),
              ),
            ),
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 14),
              child: Column(
                children: [
                  _tabSwitch(),
                  if (!isSrc) ...[
                    const SizedBox(height: 10),
                    Row(
                      children: [
                        Expanded(
                          child: TextField(
                            onChanged: (v) => setState(() => query = v),
                            decoration: InputDecoration(
                              hintText: isAi
                                  ? "搜索型号或类别，如 H100 / 特供"
                                  : "搜索型号、厂商或标签，如 5060 / 常用至强",
                              hintStyle: const TextStyle(fontSize: 13),
                              isDense: true,
                              filled: true,
                              fillColor: Colors.white,
                              prefixIcon: const Icon(Icons.search, size: 18),
                              contentPadding:
                                  const EdgeInsets.symmetric(vertical: 10),
                              border: OutlineInputBorder(
                                borderRadius: BorderRadius.circular(10),
                                borderSide:
                                    const BorderSide(color: Color(0xFFCFD8E3)),
                              ),
                              enabledBorder: OutlineInputBorder(
                                borderRadius: BorderRadius.circular(10),
                                borderSide:
                                    const BorderSide(color: Color(0xFFCFD8E3)),
                              ),
                            ),
                          ),
                        ),
                        const SizedBox(width: 8),
                        _sortButton(),
                      ],
                    ),
                    const SizedBox(height: 8),
                    Row(
                      children: [
                        if (!isAi)
                          for (final f in const ["all", "台式", "笔记本"]) ...[
                            _chip(f),
                            const SizedBox(width: 8),
                          ],
                        const Spacer(),
                        Text(isAi ? "${aiList.length} 款" : "${list.length} 款",
                            style: const TextStyle(
                                fontSize: 12, color: Colors.black45)),
                      ],
                    ),
                    const SizedBox(height: 8),
                    SizedBox(
                      height: 32,
                      child: ListView(
                        scrollDirection: Axis.horizontal,
                        children: [
                          for (final b in brands) ...[
                            _brandChip(b),
                            const SizedBox(width: 8),
                          ],
                        ],
                      ),
                    ),
                  ],
                ],
              ),
            ),
            const SizedBox(height: 6),
            if (isSrc)
              Expanded(
                child: ListView.builder(
                  padding: const EdgeInsets.fromLTRB(14, 4, 14, 12),
                  itemCount: kSources.length,
                  itemBuilder: (ctx, i) => _sourceCard(kSources[i], i),
                ),
              )
            else
              Expanded(
                child: isAi
                    ? (aiList.isEmpty
                        ? const Center(
                            child: Text("没有匹配的型号",
                                style: TextStyle(color: Colors.black38)))
                        : ListView.separated(
                            padding: const EdgeInsets.fromLTRB(14, 4, 14, 12),
                            itemCount: aiList.length,
                            separatorBuilder: (_, __) => const Divider(
                                height: 1, color: Color(0xFFE8ECF1)),
                            itemBuilder: (ctx, i) => _aiRow(aiList[i]),
                          ))
                    : (list.isEmpty
                        ? const Center(
                            child: Text("没有匹配的型号",
                                style: TextStyle(color: Colors.black38)))
                        : ListView.separated(
                            padding: const EdgeInsets.fromLTRB(14, 4, 14, 12),
                            itemCount: list.length,
                            separatorBuilder: (_, __) => const Divider(
                                height: 1, color: Color(0xFFE8ECF1)),
                            itemBuilder: (ctx, i) => _row(list[i]),
                          )),
              ),
            if (!isAi && !isSrc) _compareBar(),
            Padding(
              padding: const EdgeInsets.fromLTRB(14, 6, 14, 10),
              child: Text(
                isSrc
                    ? "链接均可在浏览器打开核对原始数据"
                    : (isAi
                        ? "算力＝BF16 密集 TFLOPS；特供卡（H20/A800/H800/5090D 系）算力与互联带宽被削减"
                        : (tab == 0
                            ? "跑分＝3DMark Time Spy 显卡分；带宽＝位宽÷8×等效速率；核显无独立显存记「共享」"
                            : "多核＝PassMark CPU Mark，单核＝PassMark Thread Rating；数值取自 rank.6idc.com 当前页面")),
                style: const TextStyle(fontSize: 10.5, color: Colors.black38),
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _tabSwitch() {
    Widget seg(String label, int idx) {
      final on = tab == idx;
      return Expanded(
        child: GestureDetector(
          onTap: () => switchTab(idx),
          child: Container(
            padding: const EdgeInsets.symmetric(vertical: 9),
            decoration: BoxDecoration(
              color: on ? Colors.white : Colors.transparent,
              borderRadius: BorderRadius.circular(9),
            ),
            alignment: Alignment.center,
            child: Text(label,
                style: TextStyle(
                    fontWeight: FontWeight.w700,
                    fontSize: 12.5,
                    color: on ? Colors.black87 : Colors.black45)),
          ),
        ),
      );
    }

    return Container(
      padding: const EdgeInsets.all(4),
      decoration: BoxDecoration(
        color: const Color(0xFFDFE4EC),
        borderRadius: BorderRadius.circular(11),
      ),
      child: Row(children: [
        seg("显卡", 0),
        seg("单核", 1),
        seg("多核", 2),
        seg("AI 卡", 3),
        seg("来源", 4),
      ]),
    );
  }

  Widget _chip(String f) {
    final on = filter == f;
    final label = f == "all" ? "全部" : f;
    return GestureDetector(
      onTap: () => setState(() => filter = f),
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 7),
        decoration: BoxDecoration(
          color: on ? const Color(0xFF1D2430) : const Color(0xFFF7F9FC),
          borderRadius: BorderRadius.circular(8),
        ),
        child: Text(label,
            style: TextStyle(
                fontSize: 12.5,
                color: on ? Colors.white : Colors.black54,
                fontWeight: FontWeight.w600)),
      ),
    );
  }

  Widget _brandChip(String b) {
    final on = brand == b;
    final label = b == "all" ? "全部厂商" : b;
    final c = b == "all" ? const Color(0xFF1D2430) : kBrandColor[b]!;
    return GestureDetector(
      onTap: () => setState(() => brand = b),
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 7),
        decoration: BoxDecoration(
          color: on ? c : const Color(0xFFF7F9FC),
          borderRadius: BorderRadius.circular(8),
        ),
        child: Row(mainAxisSize: MainAxisSize.min, children: [
          if (b != "all") ...[
            Container(
              width: 7,
              height: 7,
              decoration:
                  BoxDecoration(color: on ? Colors.white : c, shape: BoxShape.circle),
            ),
            const SizedBox(width: 5),
          ],
          Text(label,
              style: TextStyle(
                  fontSize: 12.5,
                  color: on ? Colors.white : Colors.black54,
                  fontWeight: FontWeight.w600)),
        ]),
      ),
    );
  }

  Widget _sortButton() {
    const labels = ["成绩高→低", "成绩低→高", "年份新→旧", "功耗低→高"];
    return PopupMenuButton<int>(
      initialValue: sort,
      onSelected: (m) => setState(() => sort = m),
      itemBuilder: (_) => [
        for (var i = 0; i < labels.length; i++)
          PopupMenuItem(value: i, child: Text(labels[i])),
      ],
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
        decoration: BoxDecoration(
          color: Colors.white,
          borderRadius: BorderRadius.circular(10),
          border: Border.all(color: const Color(0xFFCFD8E3)),
        ),
        child: Row(mainAxisSize: MainAxisSize.min, children: [
          Text(labels[sort], style: const TextStyle(fontSize: 12.5)),
          const Icon(Icons.arrow_drop_down, size: 18),
        ]),
      ),
    );
  }

  Widget _row(Hw h) {
    final on = selected.contains(h.name);
    final color = kBrandColor[h.brand] ?? kBlue;
    final main = mainScore(h);
    final tier = main > 0 ? tierOf(kind, main) : "待定";
    final String spec = tab == 0
        ? "显存 ${h.vram > 0 ? "${h.vram}G" : "共享"} · 带宽 ${h.bw > 0 ? "${h.bw} GB/s" : "—"} · 功耗 ${h.tdp}W"
        : "${h.cores} 核 · 功耗 ${h.tdp}W · 单核 ${h.st} / 多核 ${h.mt}";
    return InkWell(
      onTap: () => tap(h),
      child: Container(
        color: on ? const Color(0xFFEAF1FF) : Colors.transparent,
        padding: const EdgeInsets.symmetric(vertical: 10, horizontal: 6),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                Container(
                  width: 8,
                  height: 8,
                  margin: const EdgeInsets.only(right: 7),
                  decoration: BoxDecoration(color: color, shape: BoxShape.circle),
                ),
                Expanded(
                  child: Text(h.name,
                      style: const TextStyle(
                          fontSize: 14.5, fontWeight: FontWeight.w700)),
                ),
                Text(main > 0 ? "$main" : "待定",
                    style: const TextStyle(
                        fontSize: 13,
                        fontWeight: FontWeight.w800,
                        color: Colors.black87)),
                if (tab == 0 && h.tag.isNotEmpty)
                  Text("  ${h.tag}",
                      style: const TextStyle(fontSize: 10, color: Colors.black38)),
              ],
            ),
            const SizedBox(height: 6),
            Text(spec,
                style: const TextStyle(fontSize: 10.5, color: Colors.black54)),
            const SizedBox(height: 6),
            Row(
              children: [
                _miniTag(h.desktop ? "台式" : "笔记本",
                    h.desktop ? kBlue : kOrange),
                if (h.tag.isNotEmpty && tab != 0) ...[
                  const SizedBox(width: 6),
                  _miniTag(h.tag, kTagColor[h.tag] ?? Colors.grey),
                ],
                const SizedBox(width: 8),
                Expanded(
                  child: ClipRRect(
                    borderRadius: BorderRadius.circular(4),
                    child: Stack(
                      children: [
                        Container(height: 8, color: const Color(0xFFEEF1F5)),
                        FractionallySizedBox(
                          widthFactor: main > 0 ? (main / maxScore).clamp(0.02, 1.0) : 0.0,
                          child: Container(height: 8, color: color),
                        ),
                      ],
                    ),
                  ),
                ),
                const SizedBox(width: 8),
                _miniTag(tier, kTierColor[tier] ?? Colors.grey),
                const SizedBox(width: 8),
                SizedBox(
                  width: 38,
                  child: Text("${h.year}",
                      textAlign: TextAlign.right,
                      style: const TextStyle(
                          fontSize: 11.5, color: Colors.black38)),
                ),
              ],
            ),
            if (h.note.isNotEmpty) ...[
              const SizedBox(height: 5),
              Text(h.note,
                  style: const TextStyle(fontSize: 10.5, color: Colors.black45)),
            ],
          ],
        ),
      ),
    );
  }

  Widget _miniTag(String text, Color c) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 7, vertical: 2.5),
      decoration:
          BoxDecoration(color: c, borderRadius: BorderRadius.circular(5)),
      child: Text(text,
          style: const TextStyle(
              color: Colors.white, fontSize: 10, fontWeight: FontWeight.w700)),
    );
  }

  Widget _sourceCard(HwSrc s, int i) {
    return Container(
      margin: const EdgeInsets.only(bottom: 10),
      padding: const EdgeInsets.fromLTRB(14, 12, 14, 12),
      decoration: BoxDecoration(
        color: const Color(0xFFFBFCFE),
        borderRadius: BorderRadius.circular(12),
        border: Border.all(color: const Color(0xFFE2E7EE)),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text("${i + 1}. ${s.name}",
              style: const TextStyle(fontWeight: FontWeight.w800, fontSize: 14)),
          const SizedBox(height: 2),
          Text(s.what,
              style: const TextStyle(fontSize: 11.5, color: Colors.black45)),
          const SizedBox(height: 6),
          GestureDetector(
            onLongPress: () => Clipboard.setData(ClipboardData(text: s.url)),
            child: Text(s.url,
                style: const TextStyle(
                    fontSize: 12,
                    color: Color(0xFF2F6FED),
                    decoration: TextDecoration.underline)),
          ),
          const SizedBox(height: 6),
          Text(s.note,
              style:
                  const TextStyle(fontSize: 11.5, color: Colors.black54, height: 1.5)),
        ],
      ),
    );
  }

  Widget _aiRow(AiHw a) {
    final color = kBrandColor[a.brand] ?? kBlue;
    return Container(
      padding: const EdgeInsets.symmetric(vertical: 10, horizontal: 6),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Container(
                width: 8,
                height: 8,
                margin: const EdgeInsets.only(right: 7),
                decoration: BoxDecoration(color: color, shape: BoxShape.circle),
              ),
              Expanded(
                child: Text(a.name,
                    style: const TextStyle(
                        fontSize: 14.5, fontWeight: FontWeight.w700)),
              ),
              Text("${a.tflops}",
                  style: const TextStyle(
                      fontSize: 13,
                      fontWeight: FontWeight.w800,
                      color: Colors.black87)),
              const SizedBox(width: 3),
              const Text("TF",
                  style: TextStyle(fontSize: 9.5, color: Colors.black38)),
            ],
          ),
          const SizedBox(height: 7),
          Row(
            children: [
              _miniTag(a.kind, kAiKindColor[a.kind] ?? Colors.grey),
              const SizedBox(width: 8),
              Expanded(
                child: ClipRRect(
                  borderRadius: BorderRadius.circular(4),
                  child: Stack(
                    children: [
                      Container(height: 8, color: const Color(0xFFEEF1F5)),
                      FractionallySizedBox(
                        widthFactor: (a.tflops / maxTflops).clamp(0.02, 1.0),
                        child: Container(height: 8, color: color),
                      ),
                    ],
                  ),
                ),
              ),
              const SizedBox(width: 8),
              Text("${a.vram}G / ${a.bw}GB/s",
                  style: const TextStyle(fontSize: 10.5, color: Colors.black54)),
              const SizedBox(width: 6),
              SizedBox(
                width: 38,
                child: Text("${a.year}",
                    textAlign: TextAlign.right,
                    style: const TextStyle(
                        fontSize: 11.5, color: Colors.black38)),
              ),
            ],
          ),
          if (a.note.isNotEmpty) ...[
            const SizedBox(height: 5),
            Text(a.note,
                style: const TextStyle(fontSize: 10.5, color: Colors.black45)),
          ],
        ],
      ),
    );
  }

  Widget _compareBar() {
    final list = picked;
    if (list.isEmpty) return const SizedBox.shrink();
    final base = mainScore(list.first);
    return Container(
      width: double.infinity,
      color: const Color(0xFF1D2430),
      padding: const EdgeInsets.fromLTRB(12, 10, 12, 10),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              const Text("已选对比（首个为基准）",
                  style: TextStyle(color: Color(0xFF9AA7B8), fontSize: 11)),
              const Spacer(),
              GestureDetector(
                onTap: () => setState(() => selected.clear()),
                child: const Text("清空",
                    style: TextStyle(color: Colors.white54, fontSize: 12)),
              ),
            ],
          ),
          const SizedBox(height: 8),
          SizedBox(
            height: 34,
            child: ListView.separated(
              scrollDirection: Axis.horizontal,
              itemCount: list.length,
              separatorBuilder: (_, __) => const SizedBox(width: 8),
              itemBuilder: (_, i) {
                final h = list[i];
                final m = mainScore(h);
                final ratio =
                    i == 0 ? "基准" : "${(m / base).toStringAsFixed(2)}×";
                return Container(
                  padding:
                      const EdgeInsets.symmetric(horizontal: 12, vertical: 7),
                  decoration: BoxDecoration(
                    color: const Color(0xFF2B3444),
                    borderRadius: BorderRadius.circular(8),
                  ),
                  child: Text("${h.name}  $ratio",
                      style: const TextStyle(
                          color: Color(0xFFF5C184),
                          fontSize: 12,
                          fontWeight: FontWeight.w600)),
                );
              },
            ),
          ),
        ],
      ),
    );
  }
}
