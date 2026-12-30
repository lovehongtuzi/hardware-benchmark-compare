// 硬件性能对照 · 手机版 v2.2（跑分版）
// 台式与笔记本同尺对比：显卡＝3DMark Time Spy 显卡分，CPU＝PassMark CPU Mark 多核分 + PassMark 单线程分（单核列）
// （取自天梯排行榜 rank.6idc.com，与 PassMark 官方同口径），均为公开平均分近似值。
// 每行带可信度（A 多份评测互证 / B 公开平均 / C 外推）与标签备注；
// 分区：显卡 / 处理器（消费级 + 31 款常用至强）/ AI 算力卡 / 数据来源。
// 数据表 kGpu / kCpu 由 tools/sync_data.py 从 data/hardware.json 生成，请勿手工改动列表。
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

class Hw {
  final String name;
  final bool desktop; // true=台式 false=笔记本
  final int score;
  final int year;
  final String brand;
  final String conf; // A=多源实测 B=公开平均 C=模型估算
  final String tag; // 常用至强 / 冷门至强 / 中国特供 / 老卡 / 早年 …（可空）
  final String note; // 备注，可空
  final int st; // 单线程分（PassMark Thread Rating），仅 CPU 有，显卡为 0
  const Hw(this.name, this.desktop, this.score, this.year, this.brand, this.conf,
      this.tag, this.note, [this.st = 0]);
}

/// AI 算力卡：不看 3DMark，按 BF16 密集算力 + 显存 + 带宽比较
/// 数据来源：站名 + 链接 + 用途 + 口径说明
class HwSrc {
  final String name;
  final String url;
  final String what;
  final String note;
  const HwSrc(this.name, this.url, this.what, this.note);
}

class AiHw {
  final String name;
  final String kind; // 数据中心 / 工作站 / 特供 / 消费卡
  final int tflops;
  final int vram;
  final int bw;
  final int year;
  final String brand;
  final String conf;
  final String note;
  const AiHw(this.name, this.kind, this.tflops, this.vram, this.bw, this.year,
      this.brand, this.conf, this.note);
}

const List<Hw> kGpu = [
  Hw("RTX 5090", true, 58000, 2025, "NVIDIA", "A", "", ""),
  Hw("RTX 5090D", true, 56500, 2025, "NVIDIA", "B", "中国特供", "2025-01 中国特供版：AI TOPS 2375（原版 3352），显存仍 32GB/512bit，CUDA 21760 不变；游戏图形分接近原版"),
  Hw("RTX 5090D V2", true, 53000, 2025, "NVIDIA", "C", "中国特供", "2025-08 起的 D v2：显存 24GB/384bit/1344GB/s（原版 32GB/512bit/1792GB/s），AI TOPS 2375；CUDA 仍 21760，游戏分略降"),
  Hw("RTX 4090", true, 46000, 2022, "NVIDIA", "A", "", ""),
  Hw("RTX 4090D", true, 43500, 2024, "NVIDIA", "B", "中国特供", "中国特供：CUDA 14592（原版 16384），AI TOPS 1177（原版 1321），游戏图形分约低 5–8%"),
  Hw("RTX 5080", true, 40000, 2025, "NVIDIA", "A", "", ""),
  Hw("RTX 4080", true, 36500, 2022, "NVIDIA", "A", "", ""),
  Hw("RTX 5070 Ti", true, 33000, 2025, "NVIDIA", "A", "", ""),
  Hw("RX 9070 XT", true, 30000, 2025, "AMD", "A", "", "6idc 排序与本站相反（RX 9070 XT 26,817.0 / RX 7900 XTX 31,241.0），以 Time Spy 为准"),
  Hw("RX 7900 XTX", true, 29000, 2022, "AMD", "A", "", "6idc 排序与本站相反（RX 9070 XT 26,817.0 / RX 7900 XTX 31,241.0），以 Time Spy 为准"),
  Hw("RTX 4070 Ti", true, 28500, 2023, "NVIDIA", "A", "", ""),
  Hw("RX 9070", true, 27500, 2025, "AMD", "A", "", ""),
  Hw("RTX 4070 Super", true, 26500, 2024, "NVIDIA", "A", "", ""),
  Hw("RTX 3090", true, 26000, 2020, "NVIDIA", "A", "", ""),
  Hw("RTX 5070", true, 26000, 2025, "NVIDIA", "A", "", ""),
  Hw("RTX 5090 笔记本", false, 25600, 2025, "NVIDIA", "B", "", ""),
  Hw("RX 9070 GRE", true, 25500, 2025, "AMD", "A", "", "6idc 排序与本站相反（RX 9070 GRE 22,714.0 / RX 7900 XT 29,023.0），以 Time Spy 为准"),
  Hw("RX 7900 XT", true, 25000, 2022, "AMD", "A", "", "6idc 排序与本站相反（RX 9070 GRE 22,714.0 / RX 7900 XT 29,023.0），以 Time Spy 为准"),
  Hw("RX 6950 XT", true, 22500, 2022, "AMD", "A", "", ""),
  Hw("RTX 4070", true, 22000, 2023, "NVIDIA", "A", "", ""),
  Hw("RTX 3080 10G", true, 21500, 2020, "NVIDIA", "A", "", ""),
  Hw("RTX 3080 20G 魔改", true, 21500, 2020, "NVIDIA", "C", "魔改", "非公版魔改卡（20GB 显存），按同核心公版水平估值"),
  Hw("RX 6900 XT", true, 21500, 2020, "AMD", "A", "", ""),
  Hw("RX 7900 GRE", true, 21000, 2024, "AMD", "A", "", ""),
  Hw("RTX 4090 笔记本", false, 20500, 2023, "NVIDIA", "B", "", ""),
  Hw("RTX 5080 笔记本", false, 19500, 2025, "NVIDIA", "B", "", ""),
  Hw("RX 6800 XT", true, 19500, 2020, "AMD", "A", "", ""),
  Hw("RTX 5060 Ti 16G", true, 19000, 2025, "NVIDIA", "A", "", ""),
  Hw("RX 7800 XT", true, 19000, 2023, "AMD", "A", "", ""),
  Hw("RTX 5060 Ti 8G", true, 18500, 2025, "NVIDIA", "A", "", ""),
  Hw("RTX 5070 Ti 笔记本", false, 18500, 2025, "NVIDIA", "B", "", ""),
  Hw("RTX 4080 笔记本", false, 17500, 2023, "NVIDIA", "B", "", ""),
  Hw("RX 6800", true, 17500, 2020, "AMD", "A", "", ""),
  Hw("RTX 3070", true, 17000, 2020, "NVIDIA", "A", "", ""),
  Hw("RTX 4060 Ti 8G", true, 16500, 2023, "NVIDIA", "A", "", ""),
  Hw("RTX 5060", true, 16500, 2025, "NVIDIA", "A", "", ""),
  Hw("RX 7700 XT", true, 16000, 2023, "AMD", "A", "", ""),
  Hw("RX 9060 XT 16G", true, 16000, 2025, "AMD", "A", "", ""),
  Hw("RTX 5070 笔记本", false, 15500, 2025, "NVIDIA", "B", "", ""),
  Hw("RTX 3060 Ti", true, 14500, 2020, "NVIDIA", "A", "", ""),
  Hw("RX 6750 XT", true, 14500, 2022, "AMD", "A", "", ""),
  Hw("RTX 4070 笔记本", false, 14000, 2023, "NVIDIA", "B", "", ""),
  Hw("RX 9060", true, 14000, 2025, "AMD", "A", "", ""),
  Hw("RTX 4060", true, 13500, 2023, "NVIDIA", "A", "", ""),
  Hw("RX 6700 XT", true, 13500, 2021, "AMD", "A", "", ""),
  Hw("RTX 5050", true, 13000, 2025, "NVIDIA", "A", "", ""),
  Hw("RTX 5060 笔记本", false, 13000, 2025, "NVIDIA", "B", "", ""),
  Hw("RTX 3070 笔记本", false, 12500, 2021, "NVIDIA", "B", "", ""),
  Hw("RX 6650 XT", true, 12000, 2022, "AMD", "A", "", ""),
  Hw("GTX 1080 Ti", true, 12000, 2017, "NVIDIA", "A", "老卡", "Pascal 长寿命卡，二手中坚"),
  Hw("RTX 4060 笔记本 140W", false, 11500, 2023, "NVIDIA", "B", "", ""),
  Hw("RX 5700 XT", true, 11500, 2019, "AMD", "A", "老卡", "RDNA1，驱动后期才稳定"),
  Hw("RTX 3060 12G", true, 11300, 2021, "NVIDIA", "A", "", ""),
  Hw("RX 7600", true, 11000, 2023, "AMD", "A", "", ""),
  Hw("RTX 2060", true, 10000, 2019, "NVIDIA", "B", "", ""),
  Hw("RX 6600", true, 10000, 2021, "AMD", "A", "", ""),
  Hw("Arc B580", true, 10000, 2025, "Intel", "A", "", ""),
  Hw("RTX 3050 8G", true, 9600, 2022, "NVIDIA", "A", "", ""),
  Hw("RTX 3060 笔记本 130W", false, 9600, 2021, "NVIDIA", "B", "", ""),
  Hw("RTX 5050 笔记本", false, 9500, 2025, "NVIDIA", "B", "", ""),
  Hw("GTX 1080", true, 9500, 2016, "NVIDIA", "A", "老卡", ""),
  Hw("GTX 1660 Super", true, 9000, 2019, "NVIDIA", "A", "", ""),
  Hw("Arc B570", true, 9000, 2025, "Intel", "A", "", ""),
  Hw("RX Vega 64", true, 8900, 2017, "AMD", "B", "老卡", "HBM2，功耗高"),
  Hw("RTX 2060 笔记本", false, 8300, 2019, "NVIDIA", "B", "", ""),
  Hw("Arc A770 16G", true, 8300, 2022, "Intel", "A", "", ""),
  Hw("GTX 1070", true, 8000, 2016, "NVIDIA", "A", "老卡", "矿卡重灾区，二手注意"),
  Hw("GTX 980 Ti", true, 7900, 2015, "NVIDIA", "B", "老卡", ""),
  Hw("RX Vega 56", true, 7900, 2017, "AMD", "B", "老卡", "HBM2，功耗高"),
  Hw("GTX 1660", true, 7700, 2019, "NVIDIA", "A", "", ""),
  Hw("GTX 1660 Ti 笔记本", false, 7600, 2019, "NVIDIA", "B", "", ""),
  Hw("Arc A750", true, 7500, 2022, "Intel", "A", "", ""),
  Hw("RTX 3050 笔记本 95W", false, 7400, 2021, "NVIDIA", "B", "", ""),
  Hw("核显 Radeon 8060S（Strix Halo）", false, 6500, 2025, "AMD", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
  Hw("Arc A580", true, 6500, 2023, "Intel", "A", "", ""),
  Hw("GTX 980", true, 6500, 2014, "NVIDIA", "B", "老卡", ""),
  Hw("GTX 1650", true, 6300, 2019, "NVIDIA", "A", "", "6idc 排序与本站相反（GTX 1650 7,875.0 / R9 390 8,874.0），以 Time Spy 为准"),
  Hw("R9 390", true, 5800, 2015, "AMD", "B", "老卡", "6idc 排序与本站相反（GTX 1650 7,875.0 / R9 390 8,874.0），以 Time Spy 为准"),
  Hw("GTX 1060 6G", true, 5700, 2016, "NVIDIA", "B", "", ""),
  Hw("RX 580 8G", true, 5700, 2017, "AMD", "A", "老卡", "矿卡极多，二手价低"),
  Hw("GTX 1650 笔记本", false, 5500, 2019, "NVIDIA", "B", "", ""),
  Hw("GTX 970", true, 5500, 2014, "NVIDIA", "A", "老卡", "4GB 显存门事件型号；至今仍是二手主力"),
  Hw("R9 290X", true, 5400, 2013, "AMD", "B", "老卡", "发热大户，二手需看风扇"),
  Hw("RX 480 8G", true, 5400, 2016, "AMD", "A", "老卡", "矿卡极多"),
  Hw("GTX 1060 3G", true, 5100, 2016, "NVIDIA", "B", "", ""),
  Hw("GTX 1060 6G 笔记本", false, 5000, 2017, "NVIDIA", "B", "", ""),
  Hw("GTX 780 Ti", true, 4900, 2013, "NVIDIA", "B", "老卡", ""),
  Hw("GTX 1050 Ti 4G", true, 4600, 2016, "NVIDIA", "B", "", ""),
  Hw("GTX 1060 3G 笔记本", false, 4600, 2017, "NVIDIA", "B", "", ""),
  Hw("Arc A380", true, 4600, 2022, "Intel", "A", "", ""),
  Hw("GTX 780", true, 4500, 2013, "NVIDIA", "B", "老卡", ""),
  Hw("核显 Radeon 890M", false, 4000, 2024, "AMD", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
  Hw("GTX 770", true, 3900, 2013, "NVIDIA", "B", "老卡", ""),
  Hw("GTX 1050 Ti 笔记本", false, 3800, 2017, "NVIDIA", "B", "", ""),
  Hw("GTX 1050 2G", true, 3700, 2016, "NVIDIA", "B", "", ""),
  Hw("R9 280X", true, 3500, 2013, "AMD", "C", "老卡", "7970 换皮"),
  Hw("HD 7970 GHz", true, 3400, 2012, "AMD", "C", "老卡", "GCN 一代，样本少，折算值"),
  Hw("核显 Arc 140V", false, 3300, 2024, "Intel", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
  Hw("GTX 960 4G", true, 3300, 2015, "NVIDIA", "B", "老卡", "老卡，驱动已停更"),
  Hw("GTX 760", true, 3300, 2013, "NVIDIA", "B", "老卡", "二手常见入门卡"),
  Hw("GTX 1050 笔记本", false, 3100, 2017, "NVIDIA", "B", "", ""),
  Hw("核显 Radeon 780M", false, 3000, 2023, "AMD", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
  Hw("GTX 680", true, 3000, 2012, "NVIDIA", "B", "老卡", "Kepler 旗舰；驱动已停更，取稳定期社区均值"),
  Hw("GTX 580", true, 2800, 2010, "NVIDIA", "C", "老卡·折算", "Fermi 不支持 DX12，Time Spy 测不了；此数为按规格折算的估算值"),
  Hw("核显 Arc 130V", false, 2600, 2024, "Intel", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
  Hw("GTX 950", true, 2600, 2015, "NVIDIA", "B", "老卡", "老卡，驱动已停更"),
  Hw("GTX 670", true, 2600, 2012, "NVIDIA", "C", "老卡", "样本少，按 680 同架构折算"),
  Hw("GTX 660 Ti", true, 2400, 2012, "NVIDIA", "C", "老卡", "样本少，折算值"),
  Hw("GTX 570", true, 2400, 2010, "NVIDIA", "C", "老卡·折算", "同上，折算估算值"),
  Hw("核显 Radeon 760M", false, 2300, 2023, "AMD", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
  Hw("HD 6970", true, 2200, 2010, "AMD", "C", "老卡·折算", "同上，折算估算值；6idc 排序与本站相反（HD 6970 2,832.0 / GTX 750 Ti 3,904.0），以 Time Spy 为准"),
  Hw("GTX 750 Ti", true, 2100, 2014, "NVIDIA", "B", "老卡", "老卡，驱动已停更；6idc 排序与本站相反（HD 6970 2,832.0 / GTX 750 Ti 3,904.0），以 Time Spy 为准"),
  Hw("GTX 960M", false, 2100, 2015, "NVIDIA", "B", "老卡", "老卡，驱动已停更"),
  Hw("GTX 950M", false, 1900, 2015, "NVIDIA", "B", "老卡", "老卡，驱动已停更"),
  Hw("MX150 25W", false, 1900, 2017, "NVIDIA", "B", "", ""),
  Hw("GT 1030", true, 1500, 2017, "NVIDIA", "B", "", ""),
  Hw("GT 940MX GDDR5", false, 1500, 2016, "NVIDIA", "B", "", ""),
  Hw("核显 Arc 4 核（Ultra 200S）", false, 1300, 2024, "Intel", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
  Hw("核显 Iris Xe 96EU", false, 1100, 2020, "Intel", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
  Hw("核显 UHD 620", false, 400, 2017, "Intel", "B", "核显", "分数随内存频率与通道数浮动，双通道 DDR5 与单通道 DDR4 可差 40%"),
];

const List<Hw> kCpu = [
  Hw("R9-9950X3D", true, 70128, 2025, "AMD", "B", "", "Zen5 双 CCD + 3D V-Cache，游戏与多核双修；功耗高，需好散热", 4737),
  Hw("酷睿 Ultra 9 285K", true, 67230, 2024, "Intel", "B", "", "Arrow Lake 旗舰，多核退步、能效提升；需 Z890 平台", 5088),
  Hw("R9-9950X", true, 66018, 2024, "AMD", "B", "", "Zen5 16 核 32 线程，14700K 级多核的换代；AM5 平台", 4726),
  Hw("R9-7950X", true, 62455, 2022, "AMD", "B", "", "Zen4 16 核，二手性价比高；注意 DDR5 与散热", 4250),
  Hw("酷睿 Ultra 7 265K", true, 58840, 2024, "Intel", "B", "", "Arrow Lake 20 核，游戏略逊 14 代 i7，能效更好", 4929),
  Hw("i9-14900K", true, 58653, 2023, "Intel", "B", "", "14 代旗舰，频率高、功耗大；需 360 水冷，注意缩肛风险", 4689),
  Hw("i9-13900K", true, 58562, 2022, "Intel", "B", "", "13 代旗舰，与 14900K 差距很小，二手更便宜", 4592),
  Hw("R9-9955HX", false, 57413, 2025, "AMD", "B", "", "笔记本 Zen5 16 核，HX 平台功耗墙决定实际成绩", 4393),
  Hw("酷睿 Ultra 9 275HX", false, 56436, 2025, "Intel", "B", "", "笔记本 Arrow Lake-HX 旗舰，受整机功耗限制", 4693),
  Hw("R9-9900X", true, 54635, 2024, "AMD", "B", "", "Zen5 12 核，游戏略逊 X3D，多核够用", 4671),
  Hw("R9-7945HX", false, 54573, 2023, "AMD", "B", "", "笔记本 Zen4 16 核，接近台式 7900X 的多核", 4008),
  Hw("酷睿 Ultra 7 255HX", false, 49325, 2025, "Intel", "B", "", "笔记本 HX 20 核，长时间负载会掉频", 4537),
  Hw("i7-13700K", true, 45863, 2022, "Intel", "B", "", "13 代 16 核，中高端全能；功耗偏高", 4324),
  Hw("酷睿 Ultra 5 245K", true, 43506, 2024, "Intel", "B", "", "Arrow Lake 14 核，游戏不如 13600K，能效更好", 4711),
  Hw("R7-9800X3D", true, 39993, 2024, "AMD", "B", "", "游戏最强档（Zen5 + 3D 缓存），生产力一般", 4420),
  Hw("i5-14600K", true, 38691, 2023, "Intel", "B", "", "14 代甜点，游戏/生产力均衡；需注意功耗与散热", 4262),
  Hw("R7-9700X", true, 37161, 2024, "AMD", "B", "", "Zen5 8 核，65W 能效好；游戏看 X3D", 4643),
  Hw("锐龙 AI 9 HX 370", false, 35171, 2024, "AMD", "B", "", "Zen5 12 核 + 强核显，轻薄本多核强", 3937),
  Hw("i7-12700K", true, 34389, 2021, "Intel", "B", "", "12 代 12 核，二手甜点；DDR4 平台便宜", 4001),
  Hw("R7-7800X3D", true, 34291, 2023, "AMD", "B", "", "游戏神 U，纯游戏首选；多核偏弱", 3760),
  Hw("酷睿 Ultra 9 285H", false, 33746, 2025, "Intel", "B", "", "Arrow Lake-H 轻薄本旗舰，受 45W 功耗限制", 4421),
  Hw("i7-13700HX", false, 32575, 2023, "Intel", "B", "", "笔记本 16 核，接近台式 13700 的 80%", 3795),
  Hw("酷睿 Ultra 7 255H", false, 30520, 2025, "Intel", "B", "", "轻薄本 16 核，长时间负载掉频明显", 4306),
  Hw("R5-9600X", true, 30007, 2024, "AMD", "B", "", "Zen5 6 核，游戏性价比高", 4569),
  Hw("锐龙 AI 9 365", false, 29567, 2024, "AMD", "B", "", "Zen5 10 核轻薄本，多核优于 U 系列", 3861),
  Hw("R7-5800X3D", true, 28304, 2022, "AMD", "B", "", "AM4 末代游戏神 U，老平台升级首选", 3235),
  Hw("R5-7600", true, 27040, 2023, "AMD", "B", "", "Zen4 6 核入门，AM5 起步选择", 3907),
  Hw("R5-7500F", true, 26828, 2023, "AMD", "B", "", "无核显版 7600，性价比高，需独显", 3823),
  Hw("R7-5700X3D", true, 26312, 2024, "AMD", "B", "", "AM4 游戏升级件，性价比高", 2969),
  Hw("i5-14400F", true, 25760, 2024, "Intel", "B", "", "14 代 10 核入门，配中端显卡不瓶颈", 3700),
  Hw("i7-12700H", false, 25575, 2022, "Intel", "B", "", "笔记本 12 代 14 核，主流游戏本主力", 3476),
  Hw("至强 E5-2699 v4", true, 25039, 2016, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1958),
  Hw("i7-13620H", false, 24152, 2023, "Intel", "B", "", "笔记本 13 代 10 核，性价比游戏本常见", 3544),
  Hw("i5-13400", true, 23734, 2023, "Intel", "B", "", "13 代 10 核，办公 + 轻度游戏够用", 3590),
  Hw("R7-6800H", false, 23043, 2022, "AMD", "B", "", "笔记本 Zen3+，核显可低画质游戏", 3174),
  Hw("至强 E5-2698 v4", true, 22837, 2016, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2060),
  Hw("R7-3700X", true, 22453, 2019, "AMD", "B", "", "Zen2 八核，AM4 平台常青", 2654),
  Hw("R5-5600", true, 21541, 2022, "AMD", "B", "", "AM4 甜点，二手整机常见", 3254),
  Hw("至强 W-2155", true, 21063, 2017, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2568),
  Hw("R7-5800H", false, 20772, 2021, "AMD", "B", "", "笔记本 Zen3 8 核，上一代主流", 2981),
  Hw("i7-11800H", false, 19989, 2021, "Intel", "B", "", "笔记本 11 代 8 核，功耗高、发热大", 3001),
  Hw("酷睿 Ultra 9 288V", false, 19720, 2024, "Intel", "B", "", "Lunar Lake 旗舰，能效极好但多核一般", 4262),
  Hw("至强 E5-2690 v4", true, 19307, 2016, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2066),
  Hw("酷睿 Ultra 7 258V", false, 19145, 2024, "Intel", "B", "", "Lunar Lake 轻薄本，续航优先", 4008),
  Hw("i5-12400", true, 18749, 2022, "Intel", "B", "", "12 代 6 核，办公主力；带核显可无独显", 3466),
  Hw("至强 E5-2697 v3", true, 18185, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1967),
  Hw("至强 W-2145", true, 17997, 2017, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2583),
  Hw("至强 E5-2683 v4", true, 17591, 2016, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1697),
  Hw("至强 E-2288G", true, 17446, 2019, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2893),
  Hw("至强 E5-2680 v4", true, 17372, 2016, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1929),
  Hw("至强 E5-2660 v4", true, 15687, 2016, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1776),
  Hw("至强 E5-2680 v3", true, 14909, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1794),
  Hw("锐龙 7 1700", true, 14798, 2017, "AMD", "B", "早年", "Zen 八核十六线程", 1996),
  Hw("i7-10875H", false, 14618, 2020, "Intel", "B", "", "笔记本 10 代 8 核，老游戏本", 2677),
  Hw("i7-9700K", true, 14409, 2018, "Intel", "B", "", "8 核 8 线程，无超线程", 2855),
  Hw("至强 E-2176G", true, 13580, 2018, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2705),
  Hw("i7-8700K", true, 13577, 2017, "Intel", "B", "早年", "6 核 12 线程", 2712),
  Hw("至强 E5-2670 v3", true, 13497, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1687),
  Hw("至强 E5-2650 v4", true, 13316, 2016, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1678),
  Hw("锐龙 5 2600", true, 13158, 2018, "AMD", "B", "早年", "Zen+ 六核", 2232),
  Hw("至强 E5-2660 v3", true, 13064, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1804),
  Hw("R5-5500U", false, 12822, 2021, "AMD", "B", "", "轻薄本 Zen2，多核弱于标压", 2381),
  Hw("至强 E5-2680 v2", true, 12641, 2013, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1776),
  Hw("至强 E5-2667 v3", true, 12523, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2001),
  Hw("锐龙 5 1600", true, 12270, 2017, "AMD", "B", "早年", "Zen 六核十二线程", 2063),
  Hw("i5-10400F", true, 12114, 2020, "Intel", "B", "", "10 代 6 核入门，二手整机便宜", 2541),
  Hw("至强 E5-2650 v3", true, 11701, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1631),
  Hw("至强 E5-2670 v2", true, 11376, 2013, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1608),
  Hw("至强 E5-2640 v3", true, 11042, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1870),
  Hw("R5-4500U", false, 10758, 2020, "AMD", "B", "", "轻薄本 Zen2 6 核，办公够用", 2393),
  Hw("至强 E5-2630 v3", true, 10301, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1733),
  Hw("i7-5820K", true, 9816, 2014, "Intel", "B", "早年", "X99 六核十二线程，需 DDR4 四通道", 1992),
  Hw("i7-8750H", false, 9793, 2018, "Intel", "B", "", "笔记本 8 代 6 核，老游戏本仍可用", 2261),
  Hw("i5-9400F", true, 9456, 2019, "Intel", "B", "", "6 核 6 线程，无核显", 2420),
  Hw("至强 E5-2620 v4", true, 9295, 2016, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1629),
  Hw("i5-8400", true, 9222, 2017, "Intel", "B", "早年", "6 核 6 线程，办公/轻度游戏常见", 2363),
  Hw("i7-6700K", true, 8925, 2015, "Intel", "B", "早年", "6 代旗舰", 2494),
  Hw("i5-10300H", false, 8257, 2020, "Intel", "B", "", "笔记本 10 代 4 核，入门游戏本", 2517),
  Hw("i7-4790K", true, 8062, 2014, "Intel", "B", "早年", "4 代高频旗舰，二手常见", 2463),
  Hw("至强 E3-1245 v5", true, 8031, 2015, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2231),
  Hw("至强 E5-2620 v3", true, 7770, 2014, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1690),
  Hw("i7-7820HK", false, 7412, 2017, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 2114),
  Hw("i5-8300H", false, 7382, 2018, "Intel", "B", "", "笔记本 8 代 4 核 8 线程，老机器", 2229),
  Hw("至强 E3-1270 v3", true, 7255, 2013, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2190),
  Hw("i7-4770K", true, 7137, 2013, "Intel", "B", "早年", "4 代旗舰", 2160),
  Hw("至强 E3-1240 v3", true, 7020, 2013, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2146),
  Hw("i7-7700HQ", false, 6879, 2017, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 2047),
  Hw("至强 E3-1230 v3", true, 6834, 2013, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2076),
  Hw("i7-6820HQ", false, 6749, 2015, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 1926),
  Hw("i7-6700HQ", false, 6525, 2015, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 1915),
  Hw("i7-3770K", true, 6486, 2012, "Intel", "B", "早年", "3 代旗舰四核八线程", 2077),
  Hw("i5-6600K", true, 6302, 2015, "Intel", "B", "早年", "6 代可超频四核", 2314),
  Hw("锐龙 3 1200", true, 6260, 2017, "AMD", "B", "早年", "Zen 入门四核", 1925),
  Hw("至强 E3-1230 v2", true, 6190, 2012, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 1977),
  Hw("FX-8350", true, 6090, 2012, "AMD", "B", "早年", "推土机八核，功耗高", 1580),
  Hw("i3-8100", true, 6084, 2017, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 2184),
  Hw("至强 E3-1225 v5", true, 5948, 2015, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2123),
  Hw("i5-8250U", false, 5808, 2017, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 1868),
  Hw("至强 E3-1220 v5", true, 5756, 2015, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2013),
  Hw("i7-4720HQ", false, 5731, 2015, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 1853),
  Hw("i5-4690K", true, 5699, 2014, "Intel", "B", "早年", "4 代可超频四核", 2185),
  Hw("至强 E3-1225 v6", true, 5623, 2017, "Intel", "B", "常用至强", "单路 1P 取值；二手常见，注意主板平台与内存代际（DDR3/DDR4）", 2153),
  Hw("i7-2600K", true, 5485, 2011, "Intel", "B", "早年", "2 代经典八线程", 1741),
  Hw("i5-4570", true, 5239, 2013, "Intel", "B", "早年", "4 代酷睿四核", 2025),
  Hw("i5-7300HQ", false, 5080, 2017, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 1944),
  Hw("i5-3570K", true, 4970, 2012, "Intel", "B", "早年", "3 代酷睿四核", 2044),
  Hw("i5-4460", true, 4913, 2014, "Intel", "B", "早年", "4 代酷睿四核", 1902),
  Hw("i5-6300HQ", false, 4686, 2015, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 1782),
  Hw("i3-7100", true, 4310, 2017, "Intel", "B", "早年", "7 代酷睿双核", 2268),
  Hw("FX-6300", true, 4221, 2012, "AMD", "B", "早年", "推土机六核，单核很弱", 1487),
  Hw("i5-2500K", true, 4136, 2011, "Intel", "B", "早年", "2 代经典超频四核", 1696),
  Hw("i3-6100", true, 4120, 2015, "Intel", "B", "早年", "6 代酷睿双核", 2145),
  Hw("i5-2400", true, 3873, 2011, "Intel", "B", "早年", "2 代酷睿四核", 1567),
  Hw("奔腾 G5400", true, 3800, 2018, "Intel", "C", "", "6idc/PassMark 未收录，按相邻档位换算估算", 2179),
  Hw("奔腾 G4560", true, 3538, 2017, "Intel", "B", "早年", "双核四线程，当年性价比神 U", 2071),
  Hw("A10-7870K", true, 3501, 2015, "AMD", "B", "早年", "APU 四核，核显占优", 1536),
  Hw("i5-7200U", false, 3369, 2016, "Intel", "B", "早年", "早年平台，仅作量级参考（DDR3 时代）", 1728),
  Hw("i3-4130", true, 3332, 2013, "Intel", "B", "早年", "4 代酷睿双核", 1872),
  Hw("i7-920", true, 2862, 2008, "Intel", "B", "早年", "1 代酷睿四核八线程（Nehalem），三通道内存", 1214),
  Hw("i5-750", true, 2541, 2009, "Intel", "B", "早年", "1 代酷睿四核（Lynnfield），无超线程", 1221),
  Hw("i3-3220", true, 2276, 2012, "Intel", "B", "早年", "3 代酷睿双核", 1711),
  Hw("速龙 II X4 640", true, 2269, 2010, "AMD", "B", "早年", "AM3 平台四核，仅作量级参考", 1214),
  Hw("i3-2100", true, 1856, 2011, "Intel", "B", "早年", "2 代酷睿双核", 1410),
  Hw("赛扬 G1840", true, 1780, 2014, "Intel", "B", "早年", "入门双核，仅作量级参考", 1582),
  Hw("i3-530", true, 1512, 2010, "Intel", "B", "早年", "1 代酷睿双核，仅作量级参考", 1166),
];

const Color kBlue = Color(0xFF2F6FED);
const Color kOrange = Color(0xFFE07B1A);
const Map<String, Color> kBrandColor = {
  "NVIDIA": Color(0xFF4D8C1F),
  "AMD": Color(0xFFC8102E),
  "Intel": Color(0xFF0A6CD6),
  "华为": Color(0xFF7A6A5F),
};
const Map<String, Color> kTagColor = {
  "核显": Color(0xFF6B7C93),
  "老卡": Color(0xFF8A7A5C),
  "老卡·折算": Color(0xFF9B7B3E),
  "魔改": Color(0xFF8A5CD6),
  "中国特供": Color(0xFFC8102E),
  "早年": Color(0xFF8A7A5C),
  "常用至强": Color(0xFF2F7D5F),
  "冷门至强": Color(0xFF7B8698),
};
const Map<String, Color> kAiKindColor = {
  "数据中心": Color(0xFF4D8C1F),
  "工作站": Color(0xFF0A6CD6),
  "特供": Color(0xFFC8102E),
  "消费卡": Color(0xFFD9A13A),
};
const Map<String, Color> kTierColor = {
  "集显": Color(0xFF5B93F5),
  "入门": Color(0xFF3FAE8F),
  "中低": Color(0xFFD9A13A),
  "中端": Color(0xFFD4695C),
  "中高": Color(0xFF8A5CD6),
  "高端": Color(0xFFA8558F),
  "旗舰": Color(0xFFC04A8A),
};

const Map<String, Color> kConfColor = {
  "A": Color(0xFF2F7D5F),
  "B": Color(0xFF7B8698),
  "C": Color(0xFFC2703A),
};

String tierOf(bool gpu, int s) {
  if (gpu) {
    if (s < 2000) return "集显";
    if (s < 6000) return "入门";
    if (s < 10000) return "中低";
    if (s < 17000) return "中端";
    if (s < 26000) return "中高";
    if (s < 40000) return "高端";
    return "旗舰";
  } else {
    if (s < 5000) return "入门";
    if (s < 12000) return "中低";
    if (s < 22000) return "中端";
    if (s < 33000) return "中高";
    if (s < 48000) return "高端";
    return "旗舰";
  }
}

// AI 算力卡：[型号, 类别, BF16 算力, 显存GB, 带宽GB/s, 年份, 厂商, 可信度, 备注]
// 由 tools/sync_data.py 从 data/hardware.json 生成，请勿手工改动此列表
const List<HwSrc> kSources = [
  HwSrc("天梯排行榜 · CPU", "https://rank.6idc.com/cpu/", "CPU 总跑分 / 单线程 / 核心线程 / TDP，5,389 款", "本表 CPU 分数的主来源。它的总跑分就是 PassMark CPU Mark 口径（抽检与 PassMark 官方逐款相差 0.3% 左右），所以数值可以直接和别的站对比"),
  HwSrc("PassMark · cpubenchmark.net", "https://www.cpubenchmark.net/high_end_cpus.html", "CPU Mark 官方库，4,500+ 款", "用来交叉核对 6idc；两源差异超过 8% 的行已在备注里标出官方值"),
  HwSrc("PassMark · 单线程榜", "https://www.cpubenchmark.net/singleThread.html", "CPU 单线程评分（Thread Rating），5,400+ 款", "本表「单核」列的口径。总分看多核吞吐、单核看响应速度，两个一起看才不会误判老至强"),
  HwSrc("天梯排行榜 · 显卡", "https://rank.6idc.com/gpu/", "显卡 G3D 跑分，2,836 款", "只用来核对排序。本表显卡不用它：G3D 顶级卡会挤成一团（它自己记 5090D 42,306 > 5090 39,521，属样本噪声），老卡又偏宽松"),
  HwSrc("3DMark 结果库", "https://www.3dmark.com/", "Time Spy 显卡分", "本表显卡分数的口径，也是显卡性能最常用的公开基准"),
  HwSrc("TechPowerUp GPU 数据库", "https://www.techpowerup.com/gpu-specs/", "显存 / 带宽 / 核心数 / TDP 规格", "核对笔记本版、特供版（5090D / 5090D V2 / 4090D）的真实规格"),
  HwSrc("Tom's Hardware 显卡层级", "https://www.tomshardware.com/reviews/gpu-hierarchy,4320.html", "跨代相对性能层级", "用于检查跨代排序有没有明显错位"),
  HwSrc("NVIDIA / AMD / Intel 官方规格页", "https://www.nvidia.cn/geforce/graphics-cards/", "官方标称算力、显存、功耗", "AI 算力卡与消费卡的 BF16 算力以官方标称的密集算力为准"),
  HwSrc("华为昇腾", "https://www.hiascend.com/", "昇腾 910B 等国产算力卡参数", "国产卡缺少统一公开基准，只能按厂商口径取估算值"),
];

const List<AiHw> kAi = [
  AiHw("Tesla V100 32G SXM2", "数据中心", 125, 32, 900, 2017, "NVIDIA", "B", "Volta；FP16 张量密集，无 BF16"),
  AiHw("A100 40G SXM", "数据中心", 312, 40, 1555, 2020, "NVIDIA", "A", "Ampere；BF16 密集算力"),
  AiHw("A100 80G SXM", "数据中心", 312, 80, 2039, 2020, "NVIDIA", "A", "Ampere 大显存版"),
  AiHw("A800 80G", "特供", 312, 80, 2039, 2021, "NVIDIA", "B", "中国特供：算力同 A100 80G，NVLink 600→400GB/s"),
  AiHw("H100 PCIe", "数据中心", 756, 80, 2039, 2022, "NVIDIA", "A", "PCIe 版，算力约 SXM 的 76%"),
  AiHw("H100 SXM5", "数据中心", 989, 80, 3350, 2022, "NVIDIA", "A", "Hopper 旗舰，NVLink 900GB/s"),
  AiHw("H800 SXM", "特供", 989, 80, 3350, 2023, "NVIDIA", "B", "中国特供：算力同 H100 SXM，NVLink 砍到 400GB/s"),
  AiHw("H200 SXM", "数据中心", 989, 141, 4800, 2024, "NVIDIA", "A", "HBM3e，141GB/4.8TB/s"),
  AiHw("H20", "特供", 148, 96, 4000, 2024, "NVIDIA", "B", "中国特供：算力仅约 H100 SXM 的 15%，但 96GB/4TB/s 适合大模型推理"),
  AiHw("B200 SXM", "数据中心", 2250, 192, 8000, 2024, "NVIDIA", "B", "Blackwell；BF16 密集约 2.25 PFLOPS"),
  AiHw("L4", "数据中心", 121, 24, 300, 2023, "NVIDIA", "A", "72W 低功耗推理卡"),
  AiHw("L40S", "数据中心", 366, 48, 864, 2023, "NVIDIA", "A", "无 NVLink，推理+图形两用"),
  AiHw("RTX A4000", "工作站", 153, 16, 448, 2021, "NVIDIA", "B", "Ampere 单槽工作站卡"),
  AiHw("RTX A5000", "工作站", 222, 24, 768, 2021, "NVIDIA", "B", "Ampere 24G"),
  AiHw("RTX A6000", "工作站", 310, 48, 768, 2020, "NVIDIA", "B", "二手 48G 工作站卡，本地跑模型常见"),
  AiHw("RTX 6000 Ada", "工作站", 363, 48, 960, 2022, "NVIDIA", "B", "Ada 48G，FP16 张量密集"),
  AiHw("RTX PRO 6000 Blackwell", "工作站", 2000, 96, 1792, 2025, "NVIDIA", "C", "96GB 工作站旗舰；密集算力官方未单列，取估值"),
  AiHw("RTX 5090", "消费卡", 419, 32, 1792, 2025, "NVIDIA", "B", "非专业卡，单卡本地跑模型常用；列此便于与专业卡对比"),
  AiHw("RTX 5090D", "特供", 297, 32, 1792, 2025, "NVIDIA", "B", "中国特供：BF16 419→297 TFLOPS，显存仍 32GB"),
  AiHw("RTX 5090D V2", "特供", 297, 24, 1344, 2025, "NVIDIA", "C", "中国特供：显存降到 24GB、带宽 1344GB/s，AI 能力进一步受限"),
  AiHw("Radeon Instinct MI210", "数据中心", 181, 64, 1638, 2022, "AMD", "B", "AMD CDNA2，ROCm 生态"),
  AiHw("MI300X", "数据中心", 1300, 192, 5300, 2023, "AMD", "B", "192GB HBM3，大模型推理显存优势明显"),
  AiHw("Gaudi 3", "数据中心", 1835, 128, 3700, 2024, "Intel", "B", "Habana 架构，非 CUDA 生态"),
  AiHw("昇腾 910B", "数据中心", 376, 64, 1600, 2023, "华为", "C", "国产算力卡（CANN 软件栈）；参数以厂商口径为准，取估值"),
];

enum SortMode { desc, asc, year }

void main() => runApp(const HwApp());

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

class HomePage extends StatefulWidget {
  const HomePage({super.key});
  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  int tab = 0; // 0 显卡 / 1 处理器（含常用至强）/ 2 AI 算力卡 / 3 数据来源
  String filter = "all"; // all / 台式 / 笔记本
  String brand = "all";
  String conf = "all";
  String query = "";
  SortMode sort = SortMode.desc;
  final List<String> selected = [];

  bool get isAi => tab == 2;
  bool get isSrc => tab == 3;

  List<Hw> get data {
    if (tab == 0) return kGpu;
    if (tab == 1) return kCpu;
    return const [];
  }

  int get maxScore => data.map((e) => e.score).reduce((a, b) => a > b ? a : b);
  int get maxTflops => kAi.map((e) => e.tflops).reduce((a, b) => a > b ? a : b);

  List<String> get brands {
    final s = (isAi ? kAi.map((e) => e.brand) : data.map((e) => e.brand)).toSet().toList()..sort();
    return ["all", ...s];
  }

  List<AiHw> get aiRows {
    final q = query.trim().toLowerCase();
    final out = kAi.where((e) {
      if (brand != "all" && e.brand != brand) return false;
      if (conf != "all" && e.conf != conf) return false;
      if (q.isNotEmpty &&
          !e.name.toLowerCase().contains(q) &&
          !e.kind.contains(query.trim())) return false;
      return true;
    }).toList();
    out.sort((a, b) => b.tflops.compareTo(a.tflops));
    return out;
  }

  List<Hw> get rows {
    final q = query.trim().toLowerCase();
    var out = data.where((e) {
      if (filter == "台式" && !e.desktop) return false;
      if (filter == "笔记本" && e.desktop) return false;
      if (brand != "all" && e.brand != brand) return false;
      if (conf != "all" && e.conf != conf) return false;
      if (q.isNotEmpty &&
          !e.name.toLowerCase().contains(q) &&
          !e.brand.toLowerCase().contains(q) &&
          !e.tag.contains(query.trim())) return false;
      return true;
    }).toList();
    if (sort == SortMode.desc) {
      out.sort((a, b) => b.score.compareTo(a.score));
    } else if (sort == SortMode.asc) {
      out.sort((a, b) => a.score.compareTo(b.score));
    } else {
      out.sort((a, b) {
        final c = b.year.compareTo(a.year);
        return c != 0 ? c : b.score.compareTo(a.score);
      });
    }
    return out;
  }

  void switchTab(int t) {
    setState(() {
      tab = t;
      brand = "all";
      conf = "all";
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
              child: Text("v2.1",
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
                        ? "跑分从哪来、怎么核对、哪些站口径不一样 · 长按可复制链接"
                        : (isAi
                            ? "AI 算力卡按 BF16 密集算力比，另列显存与带宽 · 不看 3DMark"
                            : (tab == 1
                                ? "PassMark CPU Mark 多核 · 含 31 款常用至强 · 点按最多 4 项看倍数"
                                : "台式与笔记本同尺对比 · 点按最多 4 项看倍数")),
                    style: TextStyle(fontSize: 12, color: Colors.black54)),
              ),
            ),
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 14),
              child: Column(
                children: [
                  _tabSwitch(),
                  if (isSrc) const SizedBox(height: 8),
                  if (!isSrc) ...[
                  const SizedBox(height: 10),
                  Row(
                    children: [
                      Expanded(
                        child: TextField(
                          onChanged: (v) => setState(() => query = v),
                          decoration: InputDecoration(
                            hintText: isAi ? "搜索型号或类别，如 H100 / 特供" : "搜索型号、厂商或标签，如 5060 / 常用至强",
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
                  const SizedBox(height: 8),
                  SizedBox(
                    height: 30,
                    child: ListView(
                      scrollDirection: Axis.horizontal,
                      children: [
                        for (final c in const ["all", "A", "B", "C"]) ...[
                          _confChip(c),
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
            if (tab < 2) _compareBar(),
            Padding(
              padding: const EdgeInsets.fromLTRB(14, 6, 14, 10),
              child: Text(
                isSrc
                    ? "以上链接均可在浏览器打开核对原始数据；本表数值为公开平均分整理"
                    : (isAi
                        ? "算力＝BF16 密集 TFLOPS；特供卡（H20/A800/H800/5090D 系）算力与 NVLink 被削减，选型看显存与带宽更实际"
                        : (tab == 0
                            ? "跑分＝3DMark Time Spy 显卡分；老卡·折算＝无 DX12 规格折算；A ±5% / B ±10–15% / C ±20–30%"
                            : "跑分＝PassMark CPU Mark 多核（与 rank.6idc.com、PassMark 官方同口径）；至强为单路 1P 取值；A ±5% / B ±10–15% / C ±20–30%")),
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
            padding: const EdgeInsets.symmetric(vertical: 10),
            decoration: BoxDecoration(
              color: on ? Colors.white : Colors.transparent,
              borderRadius: BorderRadius.circular(9),
            ),
            alignment: Alignment.center,
            child: Text(label,
                style: TextStyle(
                    fontWeight: FontWeight.w700,
                    fontSize: 14,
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
        seg("处理器", 1),
        seg("AI 卡", 2),
        seg("来源", 3),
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
              decoration: BoxDecoration(color: on ? Colors.white : c, shape: BoxShape.circle),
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
    const labels = {
      SortMode.desc: "性能高→低",
      SortMode.asc: "性能低→高",
      SortMode.year: "年份新→旧",
    };
    return PopupMenuButton<SortMode>(
      initialValue: sort,
      onSelected: (m) => setState(() => sort = m),
      itemBuilder: (_) => SortMode.values
          .map((m) => PopupMenuItem(value: m, child: Text(labels[m]!)))
          .toList(),
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
        decoration: BoxDecoration(
          color: Colors.white,
          borderRadius: BorderRadius.circular(10),
          border: Border.all(color: const Color(0xFFCFD8E3)),
        ),
        child: Row(mainAxisSize: MainAxisSize.min, children: [
          Text(labels[sort]!, style: const TextStyle(fontSize: 12.5)),
          const Icon(Icons.arrow_drop_down, size: 18),
        ]),
      ),
    );
  }

  Widget _row(Hw h) {
    final on = selected.contains(h.name);
    final color = kBrandColor[h.brand] ?? kBlue;
    final tier = tierOf(tab == 0, h.score);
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
                Text("${h.score}",
                    style: TextStyle(
                        fontSize: 13,
                        fontWeight: FontWeight.w800,
                        color: Colors.black87)),
                if (h.st > 0)
                  Text("  单核${h.st}",
                      style: const TextStyle(fontSize: 10.5, color: Colors.black45)),
              ],
            ),
            const SizedBox(height: 7),
            Row(
              children: [
                _miniTag(h.desktop ? "台式" : "笔记本",
                    h.desktop ? kBlue : kOrange),
                const SizedBox(width: 8),
                Expanded(
                  child: ClipRRect(
                    borderRadius: BorderRadius.circular(4),
                    child: Stack(
                      children: [
                        Container(height: 8, color: const Color(0xFFEEF1F5)),
                        FractionallySizedBox(
                          widthFactor: (h.score / maxScore).clamp(0.02, 1.0),
                          child: Container(height: 8, color: color),
                        ),
                      ],
                    ),
                  ),
                ),
                const SizedBox(width: 8),
                _miniTag(tier, kTierColor[tier] ?? Colors.grey),
                const SizedBox(width: 6),
                _miniTag(h.conf, kConfColor[h.conf] ?? Colors.grey),
                if (h.tag.isNotEmpty) ...[
                  const SizedBox(width: 6),
                  _miniTag(h.tag, kTagColor[h.tag] ?? Colors.grey),
                ],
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

  Widget _confChip(String c) {
    final on = conf == c;
    final label = c == "all" ? "全部可信度" : "$c 级";
    final col = c == "all" ? const Color(0xFF1D2430) : (kConfColor[c] ?? Colors.grey);
    return GestureDetector(
      onTap: () => setState(() => conf = c),
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 11, vertical: 6),
        decoration: BoxDecoration(
          color: on ? col : const Color(0xFFF7F9FC),
          borderRadius: BorderRadius.circular(8),
        ),
        child: Text(label,
            style: TextStyle(
                fontSize: 12,
                fontWeight: FontWeight.w600,
                color: on ? Colors.white : Colors.black54)),
      ),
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
              style: const TextStyle(fontSize: 11.5, color: Colors.black54, height: 1.5)),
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
              _miniTag(a.conf, kConfColor[a.conf] ?? Colors.grey),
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
    final base = list.first.score;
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
                final ratio = i == 0
                    ? "基准"
                    : "${(h.score / base).toStringAsFixed(2)}×";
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
