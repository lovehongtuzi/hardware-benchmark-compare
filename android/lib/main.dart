// 硬件性能对照 · 手机版 v1.5（跑分版）
// 台式与笔记本同尺对比：显卡＝3DMark Time Spy 显卡分，CPU＝Cinebench R23 多核分，
// 均为公开平均分近似值，受功耗墙/散热影响实际有 ±10% 浮动。
// 每行带可信度：A 多份评测互证 / B 公开平均 / C 按核心数×频率外推。
// 数据表 kGpu / kCpu 由 tools/sync_data.py 从 data/hardware.json 生成，请勿手工改动列表。
import 'package:flutter/material.dart';

class Hw {
  final String name;
  final bool desktop; // true=台式 false=笔记本
  final int score;
  final int year;
  final String brand;
  final String conf; // A=多源实测 B=公开平均 C=模型估算
  const Hw(this.name, this.desktop, this.score, this.year, this.brand, this.conf);
}

const List<Hw> kGpu = [
  Hw("核显 UHD 620", false, 400, 2017, "Intel", "B"),
  Hw("核显 Iris Xe 96EU", false, 1100, 2020, "Intel", "B"),
  Hw("核显 Arc 4 核（Ultra 200S）", false, 1300, 2024, "Intel", "B"),
  Hw("核显 Arc 130V", false, 2600, 2024, "Intel", "B"),
  Hw("核显 Arc 140V", false, 3300, 2024, "Intel", "B"),
  Hw("核显 Radeon 760M", false, 2300, 2023, "AMD", "B"),
  Hw("核显 Radeon 780M", false, 3000, 2023, "AMD", "B"),
  Hw("核显 Radeon 890M", false, 4000, 2024, "AMD", "B"),
  Hw("核显 Radeon 8060S（Strix Halo）", false, 6500, 2025, "AMD", "B"),
  Hw("GT 1030", true, 1500, 2017, "NVIDIA", "B"),
  Hw("GTX 750 Ti", true, 2100, 2014, "NVIDIA", "B"),
  Hw("GTX 950M", false, 1900, 2015, "NVIDIA", "B"),
  Hw("GT 940MX GDDR5", false, 1500, 2016, "NVIDIA", "B"),
  Hw("MX150 25W", false, 1900, 2017, "NVIDIA", "B"),
  Hw("GTX 960M", false, 2100, 2015, "NVIDIA", "B"),
  Hw("GTX 950", true, 2600, 2015, "NVIDIA", "B"),
  Hw("GTX 960 4G", true, 3300, 2015, "NVIDIA", "B"),
  Hw("GTX 1050 笔记本", false, 3100, 2017, "NVIDIA", "B"),
  Hw("GTX 1050 2G", true, 3700, 2016, "NVIDIA", "B"),
  Hw("GTX 1050 Ti 笔记本", false, 3800, 2017, "NVIDIA", "B"),
  Hw("GTX 1050 Ti 4G", true, 4600, 2016, "NVIDIA", "B"),
  Hw("GTX 1060 3G 笔记本", false, 4600, 2017, "NVIDIA", "B"),
  Hw("GTX 1060 3G", true, 5100, 2016, "NVIDIA", "B"),
  Hw("GTX 1060 6G 笔记本", false, 5000, 2017, "NVIDIA", "B"),
  Hw("GTX 1060 6G", true, 5700, 2016, "NVIDIA", "B"),
  Hw("GTX 1650 笔记本", false, 5500, 2019, "NVIDIA", "B"),
  Hw("GTX 1650", true, 6300, 2019, "NVIDIA", "A"),
  Hw("GTX 1660 Ti 笔记本", false, 7600, 2019, "NVIDIA", "B"),
  Hw("GTX 1660", true, 7700, 2019, "NVIDIA", "A"),
  Hw("GTX 1660 Super", true, 9000, 2019, "NVIDIA", "A"),
  Hw("RTX 2060 笔记本", false, 8300, 2019, "NVIDIA", "B"),
  Hw("RTX 2060", true, 10000, 2019, "NVIDIA", "B"),
  Hw("RTX 3050 笔记本 95W", false, 7400, 2021, "NVIDIA", "B"),
  Hw("RTX 3050 8G", true, 9600, 2022, "NVIDIA", "A"),
  Hw("RTX 3060 笔记本 130W", false, 9600, 2021, "NVIDIA", "B"),
  Hw("RTX 3060 12G", true, 11300, 2021, "NVIDIA", "A"),
  Hw("RTX 3060 Ti", true, 14500, 2020, "NVIDIA", "A"),
  Hw("RTX 3070 笔记本", false, 12500, 2021, "NVIDIA", "B"),
  Hw("RTX 3070", true, 17000, 2020, "NVIDIA", "A"),
  Hw("RTX 3080 10G", true, 21500, 2020, "NVIDIA", "A"),
  Hw("RTX 3080 20G 魔改", true, 21500, 2020, "NVIDIA", "C"),
  Hw("RTX 3090", true, 26000, 2020, "NVIDIA", "A"),
  Hw("RTX 4060 笔记本 140W", false, 11500, 2023, "NVIDIA", "B"),
  Hw("RTX 4060", true, 13500, 2023, "NVIDIA", "A"),
  Hw("RTX 4060 Ti 8G", true, 16500, 2023, "NVIDIA", "A"),
  Hw("RTX 4070 笔记本", false, 14000, 2023, "NVIDIA", "B"),
  Hw("RTX 4070", true, 22000, 2023, "NVIDIA", "A"),
  Hw("RTX 4070 Super", true, 26500, 2024, "NVIDIA", "A"),
  Hw("RTX 4070 Ti", true, 28500, 2023, "NVIDIA", "A"),
  Hw("RTX 4080 笔记本", false, 17500, 2023, "NVIDIA", "B"),
  Hw("RTX 4080", true, 36500, 2022, "NVIDIA", "A"),
  Hw("RTX 4090 笔记本", false, 20500, 2023, "NVIDIA", "B"),
  Hw("RTX 4090", true, 46000, 2022, "NVIDIA", "A"),
  Hw("RTX 5050 笔记本", false, 9500, 2025, "NVIDIA", "B"),
  Hw("RTX 5050", true, 13000, 2025, "NVIDIA", "A"),
  Hw("RTX 5060 笔记本", false, 13000, 2025, "NVIDIA", "B"),
  Hw("RTX 5060", true, 16500, 2025, "NVIDIA", "A"),
  Hw("RTX 5060 Ti 8G", true, 18500, 2025, "NVIDIA", "A"),
  Hw("RTX 5060 Ti 16G", true, 19000, 2025, "NVIDIA", "A"),
  Hw("RTX 5070 笔记本", false, 15500, 2025, "NVIDIA", "B"),
  Hw("RTX 5070", true, 26000, 2025, "NVIDIA", "A"),
  Hw("RTX 5070 Ti 笔记本", false, 18500, 2025, "NVIDIA", "B"),
  Hw("RTX 5070 Ti", true, 33000, 2025, "NVIDIA", "A"),
  Hw("RTX 5080 笔记本", false, 19500, 2025, "NVIDIA", "B"),
  Hw("RTX 5080", true, 40000, 2025, "NVIDIA", "A"),
  Hw("RTX 5090 笔记本", false, 25600, 2025, "NVIDIA", "B"),
  Hw("RTX 5090", true, 58000, 2025, "NVIDIA", "A"),
  Hw("RX 6600", true, 10000, 2021, "AMD", "A"),
  Hw("RX 6650 XT", true, 12000, 2022, "AMD", "A"),
  Hw("RX 6700 XT", true, 13500, 2021, "AMD", "A"),
  Hw("RX 6750 XT", true, 14500, 2022, "AMD", "A"),
  Hw("RX 6800", true, 17500, 2020, "AMD", "A"),
  Hw("RX 6800 XT", true, 19500, 2020, "AMD", "A"),
  Hw("RX 6900 XT", true, 21500, 2020, "AMD", "A"),
  Hw("RX 6950 XT", true, 22500, 2022, "AMD", "A"),
  Hw("RX 7600", true, 11000, 2023, "AMD", "A"),
  Hw("RX 7700 XT", true, 16000, 2023, "AMD", "A"),
  Hw("RX 7800 XT", true, 19000, 2023, "AMD", "A"),
  Hw("RX 7900 GRE", true, 21000, 2024, "AMD", "A"),
  Hw("RX 7900 XT", true, 25000, 2022, "AMD", "A"),
  Hw("RX 7900 XTX", true, 29000, 2022, "AMD", "A"),
  Hw("RX 9060", true, 14000, 2025, "AMD", "A"),
  Hw("RX 9060 XT 16G", true, 16000, 2025, "AMD", "A"),
  Hw("RX 9070 GRE", true, 25500, 2025, "AMD", "A"),
  Hw("RX 9070", true, 27500, 2025, "AMD", "A"),
  Hw("RX 9070 XT", true, 30000, 2025, "AMD", "A"),
  Hw("Arc A380", true, 4600, 2022, "Intel", "A"),
  Hw("Arc A580", true, 6500, 2023, "Intel", "A"),
  Hw("Arc A750", true, 7500, 2022, "Intel", "A"),
  Hw("Arc A770 16G", true, 8300, 2022, "Intel", "A"),
  Hw("Arc B570", true, 9000, 2025, "Intel", "A"),
  Hw("Arc B580", true, 10000, 2025, "Intel", "A"),
];

const List<Hw> kCpu = [
  Hw("i5-7200U", false, 1900, 2016, "Intel", "B"),
  Hw("奔腾 G5400", true, 2000, 2018, "Intel", "B"),
  Hw("至强 E5-2609 v2", true, 2600, 2013, "Intel", "B"),
  Hw("i5-8250U", false, 2800, 2017, "Intel", "B"),
  Hw("至强 E3-1220 v2", true, 3000, 2012, "Intel", "B"),
  Hw("i5-6300HQ", false, 3100, 2015, "Intel", "B"),
  Hw("至强 E3-1220 v3", true, 3100, 2013, "Intel", "B"),
  Hw("i3-8100", true, 3300, 2017, "Intel", "A"),
  Hw("i5-7300HQ", false, 3300, 2017, "Intel", "B"),
  Hw("至强 E5-2609 v3", true, 3300, 2014, "Intel", "B"),
  Hw("i7-4720HQ", false, 3400, 2015, "Intel", "B"),
  Hw("至强 E3-1225 v5", true, 3400, 2015, "Intel", "B"),
  Hw("至强 W-2102", true, 3400, 2017, "Intel", "B"),
  Hw("至强 E3-1220 v5", true, 3600, 2015, "Intel", "B"),
  Hw("至强 W-2104", true, 3600, 2017, "Intel", "B"),
  Hw("至强 E-2124", true, 3700, 2018, "Intel", "B"),
  Hw("至强 E3-1220 v6", true, 3700, 2017, "Intel", "B"),
  Hw("至强 E-2224", true, 3800, 2019, "Intel", "B"),
  Hw("至强 E3-1225 v6", true, 3900, 2017, "Intel", "B"),
  Hw("R5-4500U", false, 4000, 2020, "AMD", "B"),
  Hw("i7-6700HQ", false, 4000, 2015, "Intel", "B"),
  Hw("至强 E-2234", true, 4000, 2019, "Intel", "B"),
  Hw("至强 E5-2623 v3", true, 4000, 2014, "Intel", "B"),
  Hw("至强 E5-2623 v4", true, 4000, 2016, "Intel", "B"),
  Hw("至强 W-2123", true, 4000, 2017, "Intel", "B"),
  Hw("至强 E3-1230 v2", true, 4100, 2012, "Intel", "B"),
  Hw("至强 W-2223", true, 4100, 2019, "Intel", "B"),
  Hw("i7-6820HQ", false, 4200, 2015, "Intel", "B"),
  Hw("至强 E3-1240 v2", true, 4200, 2012, "Intel", "B"),
  Hw("至强 E5-2609 v4", true, 4200, 2016, "Intel", "B"),
  Hw("i7-7700HQ", false, 4300, 2017, "Intel", "B"),
  Hw("至强 E3-1270 v2", true, 4300, 2012, "Intel", "B"),
  Hw("至强 E3-1230 v3", true, 4400, 2013, "Intel", "B"),
  Hw("至强 E3-1231 v3", true, 4400, 2013, "Intel", "B"),
  Hw("至强 W-2125", true, 4400, 2017, "Intel", "B"),
  Hw("至强 E3-1240 v3", true, 4500, 2013, "Intel", "B"),
  Hw("至强 E3-1245 v3", true, 4500, 2013, "Intel", "B"),
  Hw("至强 E5-2637 v3", true, 4500, 2014, "Intel", "B"),
  Hw("至强 E5-2637 v4", true, 4500, 2016, "Intel", "B"),
  Hw("至强 W-2225", true, 4500, 2019, "Intel", "B"),
  Hw("i5-8300H", false, 4600, 2018, "Intel", "B"),
  Hw("至强 E3-1270 v3", true, 4600, 2013, "Intel", "B"),
  Hw("至强 E3-1271 v3", true, 4600, 2013, "Intel", "B"),
  Hw("至强 E3-1275 v3", true, 4600, 2013, "Intel", "B"),
  Hw("至强 E3-1505M v5", false, 4600, 2015, "Intel", "B"),
  Hw("至强 E5-1620 v2", true, 4600, 2013, "Intel", "B"),
  Hw("至强 E5-1620 v3", true, 4600, 2014, "Intel", "B"),
  Hw("至强 E5-2620 v2", true, 4600, 2013, "Intel", "B"),
  Hw("至强 Silver 4112", true, 4600, 2017, "Intel", "C"),
  Hw("至强 E-2274G", true, 4700, 2019, "Intel", "B"),
  Hw("至强 E3-1280 v3", true, 4700, 2013, "Intel", "B"),
  Hw("至强 E5-1620 v4", true, 4800, 2016, "Intel", "B"),
  Hw("至强 E5-1630 v3", true, 4800, 2014, "Intel", "B"),
  Hw("至强 E3-1230 v5", true, 4900, 2015, "Intel", "B"),
  Hw("至强 E5-1630 v4", true, 4900, 2016, "Intel", "B"),
  Hw("R5-5500U", false, 5000, 2021, "AMD", "B"),
  Hw("i7-7820HK", false, 5000, 2017, "Intel", "B"),
  Hw("至强 E3-1240 v5", true, 5000, 2015, "Intel", "B"),
  Hw("至强 E3-1245 v5", true, 5000, 2015, "Intel", "B"),
  Hw("至强 E3-1535M v5", false, 5000, 2015, "Intel", "B"),
  Hw("至强 E3-1270 v5", true, 5100, 2015, "Intel", "B"),
  Hw("至强 E3-1275 v5", true, 5100, 2015, "Intel", "B"),
  Hw("至强 E3-1545M v5", false, 5100, 2015, "Intel", "B"),
  Hw("至强 E3-1280 v5", true, 5200, 2015, "Intel", "B"),
  Hw("至强 E5-2620 v3", true, 5200, 2014, "Intel", "B"),
  Hw("至强 Gold 5122", true, 5200, 2017, "Intel", "C"),
  Hw("i5-10300H", false, 5300, 2020, "Intel", "B"),
  Hw("至强 E3-1230 v6", true, 5300, 2017, "Intel", "B"),
  Hw("至强 E5-2630 v2", true, 5300, 2013, "Intel", "B"),
  Hw("至强 Gold 5222", true, 5300, 2019, "Intel", "C"),
  Hw("至强 E3-1240 v6", true, 5400, 2017, "Intel", "B"),
  Hw("至强 E3-1245 v6", true, 5400, 2017, "Intel", "B"),
  Hw("至强 E3-1270 v6", true, 5500, 2017, "Intel", "B"),
  Hw("至强 E3-1275 v6", true, 5500, 2017, "Intel", "B"),
  Hw("至强 Bronze 3104", true, 5600, 2017, "Intel", "C"),
  Hw("至强 E3-1280 v6", true, 5600, 2017, "Intel", "B"),
  Hw("至强 Bronze 3204", true, 5700, 2017, "Intel", "C"),
  Hw("至强 E-2126G", true, 5900, 2018, "Intel", "B"),
  Hw("至强 E5-2640 v2", true, 5900, 2013, "Intel", "B"),
  Hw("至强 E5-2620 v4", true, 6000, 2016, "Intel", "B"),
  Hw("至强 E-2236", true, 6100, 2019, "Intel", "B"),
  Hw("至强 Silver 4108", true, 6300, 2017, "Intel", "C"),
  Hw("至强 E-2146G", true, 6500, 2018, "Intel", "B"),
  Hw("至强 E-2246G", true, 6600, 2019, "Intel", "B"),
  Hw("至强 E5-1650 v2", true, 6600, 2013, "Intel", "B"),
  Hw("至强 E5-1650 v3", true, 6600, 2014, "Intel", "B"),
  Hw("至强 E5-2643 v3", true, 6600, 2014, "Intel", "B"),
  Hw("至强 E-2136", true, 6700, 2018, "Intel", "B"),
  Hw("至强 E5-2630 v3", true, 6700, 2014, "Intel", "B"),
  Hw("至强 E5-2630 v4", true, 6700, 2016, "Intel", "B"),
  Hw("至强 W-2133", true, 6700, 2017, "Intel", "B"),
  Hw("至强 Bronze 3106", true, 6800, 2017, "Intel", "C"),
  Hw("至强 E5-2643 v4", true, 6800, 2016, "Intel", "B"),
  Hw("至强 E-2176G", true, 6900, 2018, "Intel", "B"),
  Hw("至强 W-2135", true, 6900, 2017, "Intel", "B"),
  Hw("至强 E-2276G", true, 7000, 2019, "Intel", "B"),
  Hw("至强 E5-1660 v2", true, 7000, 2013, "Intel", "B"),
  Hw("至强 W-2235", true, 7000, 2019, "Intel", "B"),
  Hw("至强 E-2186G", true, 7100, 2018, "Intel", "B"),
  Hw("至强 E5-1650 v4", true, 7100, 2016, "Intel", "B"),
  Hw("至强 E5-2650 v2", true, 7100, 2013, "Intel", "B"),
  Hw("至强 E5-2640 v3", true, 7200, 2014, "Intel", "B"),
  Hw("至强 E5-2640 v4", true, 7200, 2016, "Intel", "B"),
  Hw("至强 Silver 4110", true, 7200, 2017, "Intel", "C"),
  Hw("至强 E-2286G", true, 7300, 2019, "Intel", "B"),
  Hw("至强 Silver 4208", true, 7400, 2019, "Intel", "C"),
  Hw("至强 E5-2660 v2", true, 7700, 2013, "Intel", "B"),
  Hw("i7-8750H", false, 7800, 2018, "Intel", "B"),
  Hw("至强 E5-2650 v4", true, 7800, 2016, "Intel", "B"),
  Hw("至强 Silver 4114", true, 7900, 2017, "Intel", "C"),
  Hw("i5-10400F", true, 8000, 2020, "Intel", "A"),
  Hw("至强 E5-2650 v3", true, 7600, 2014, "Intel", "B"),
  Hw("至强 Silver 4309Y", true, 8000, 2021, "Intel", "C"),
  Hw("至强 E5-2660 v4", true, 8300, 2016, "Intel", "B"),
  Hw("至强 E5-2670 v2", true, 8300, 2013, "Intel", "B"),
  Hw("至强 Silver 4210", true, 8300, 2019, "Intel", "C"),
  Hw("至强 Silver 4116", true, 8400, 2017, "Intel", "C"),
  Hw("至强 E5-1660 v3", true, 8700, 2014, "Intel", "B"),
  Hw("至强 E5-2660 v3", true, 8100, 2014, "Intel", "B"),
  Hw("至强 E5-2680 v2", true, 8800, 2013, "Intel", "B"),
  Hw("至强 E-2278G", true, 8900, 2019, "Intel", "B"),
  Hw("至强 E5-2667 v3", true, 9000, 2014, "Intel", "B"),
  Hw("至强 Gold 5115", true, 9000, 2017, "Intel", "C"),
  Hw("至强 E5-1680 v3", true, 9100, 2014, "Intel", "B"),
  Hw("至强 E5-2667 v4", true, 9100, 2016, "Intel", "B"),
  Hw("至强 Silver 4214", true, 9100, 2019, "Intel", "C"),
  Hw("至强 W-2145", true, 9100, 2017, "Intel", "B"),
  Hw("至强 E5-2670 v4", true, 9200, 2016, "Intel", "B"),
  Hw("至强 E5-1680 v2", true, 9300, 2013, "Intel", "B"),
  Hw("至强 E5-2670 v3", true, 9000, 2014, "Intel", "B"),
  Hw("至强 E5-2690 v2", true, 9300, 2013, "Intel", "B"),
  Hw("至强 E-2288G", true, 9400, 2019, "Intel", "B"),
  Hw("至强 E5-1660 v4", true, 9400, 2016, "Intel", "B"),
  Hw("i7-10875H", false, 9500, 2020, "Intel", "B"),
  Hw("至强 Gold 6134", true, 9500, 2017, "Intel", "C"),
  Hw("至强 E5-2695 v2", true, 9600, 2013, "Intel", "B"),
  Hw("至强 Gold 5215", true, 9600, 2019, "Intel", "C"),
  Hw("至强 Gold 5315Y", true, 9600, 2021, "Intel", "C"),
  Hw("至强 W-2245", true, 9600, 2019, "Intel", "B"),
  Hw("至强 Gold 5217", true, 9700, 2019, "Intel", "C"),
  Hw("至强 W-3223", true, 9700, 2019, "Intel", "B"),
  Hw("至强 E5-2683 v3", true, 9800, 2014, "Intel", "B"),
  Hw("至强 Gold 5120", true, 9800, 2017, "Intel", "C"),
  Hw("至强 E5-2680 v4", true, 9900, 2016, "Intel", "B"),
  Hw("至强 Gold 5118", true, 9900, 2017, "Intel", "C"),
  Hw("至强 E5-2680 v3", true, 9700, 2014, "Intel", "B"),
  Hw("至强 E5-2683 v4", true, 10200, 2016, "Intel", "B"),
  Hw("至强 E5-2697 v2", true, 10200, 2013, "Intel", "B"),
  Hw("至强 E5-2690 v3", true, 10400, 2014, "Intel", "B"),
  Hw("至强 Silver 4310", true, 10500, 2021, "Intel", "C"),
  Hw("至强 Silver 4410Y", true, 10500, 2023, "Intel", "C"),
  Hw("至强 W-2155", true, 10600, 2017, "Intel", "B"),
  Hw("至强 E5-2690 v4", true, 10700, 2016, "Intel", "B"),
  Hw("至强 Gold 6126", true, 10700, 2017, "Intel", "C"),
  Hw("至强 E5-2695 v3", true, 10800, 2014, "Intel", "B"),
  Hw("至强 Silver 4216", true, 10900, 2019, "Intel", "C"),
  Hw("至强 W-2255", true, 10900, 2019, "Intel", "B"),
  Hw("R5-5600", true, 11000, 2022, "AMD", "A"),
  Hw("至强 Silver 4416+", true, 11000, 2023, "Intel", "C"),
  Hw("酷睿 Ultra 7 258V", false, 11000, 2024, "Intel", "B"),
  Hw("至强 E5-2695 v4", true, 11300, 2016, "Intel", "B"),
  Hw("至强 Gold 6128", true, 11400, 2017, "Intel", "C"),
  Hw("至强 Platinum 8153", true, 11400, 2017, "Intel", "C"),
  Hw("至强 E5-2697 v3", true, 11500, 2014, "Intel", "B"),
  Hw("至强 Gold 6334", true, 11500, 2021, "Intel", "C"),
  Hw("酷睿 Ultra 9 288V", false, 11500, 2024, "Intel", "B"),
  Hw("至强 Gold 5218", true, 11600, 2019, "Intel", "C"),
  Hw("至强 Gold 6132", true, 11700, 2017, "Intel", "C"),
  Hw("至强 E5-2697A v4", true, 11800, 2016, "Intel", "B"),
  Hw("至强 Silver 4215", true, 11800, 2019, "Intel", "C"),
  Hw("至强 E5-2698 v3", true, 11900, 2014, "Intel", "B"),
  Hw("至强 Gold 6130", true, 11900, 2017, "Intel", "C"),
  Hw("R7-5800H", false, 12000, 2021, "AMD", "B"),
  Hw("i7-11800H", false, 12000, 2021, "Intel", "B"),
  Hw("至强 Silver 4314", true, 12000, 2021, "Intel", "C"),
  Hw("至强 Gold 5220", true, 12200, 2019, "Intel", "C"),
  Hw("至强 W-2175", true, 12300, 2017, "Intel", "B"),
  Hw("至强 E5-2686 v4", true, 12400, 2016, "Intel", "B"),
  Hw("至强 E5-2697 v4", true, 12400, 2016, "Intel", "B"),
  Hw("至强 Gold 6140", true, 12400, 2017, "Intel", "C"),
  Hw("R7-6800H", false, 12500, 2022, "AMD", "B"),
  Hw("i5-12400", true, 12500, 2022, "Intel", "A"),
  Hw("至强 Gold 6136", true, 12500, 2017, "Intel", "C"),
  Hw("至强 W-3235", true, 12600, 2019, "Intel", "B"),
  Hw("至强 Gold 6138", true, 12700, 2017, "Intel", "C"),
  Hw("至强 W-2265", true, 12800, 2019, "Intel", "B"),
  Hw("至强 Gold 6142", true, 12900, 2017, "Intel", "C"),
  Hw("至强 E5-2699 v3", true, 13000, 2014, "Intel", "B"),
  Hw("至强 Gold 6230", true, 13000, 2019, "Intel", "C"),
  Hw("至强 Silver 4316", true, 13000, 2021, "Intel", "C"),
  Hw("至强 E5-2698 v4", true, 13100, 2016, "Intel", "B"),
  Hw("至强 Gold 6144", true, 13300, 2017, "Intel", "C"),
  Hw("至强 Gold 6234", true, 13400, 2019, "Intel", "C"),
  Hw("至强 W-3323", true, 13400, 2021, "Intel", "C"),
  Hw("R7-5700X3D", true, 13500, 2024, "AMD", "A"),
  Hw("i7-13620H", false, 13500, 2023, "Intel", "B"),
  Hw("至强 Gold 6146", true, 13600, 2017, "Intel", "C"),
  Hw("至强 Gold 6148", true, 13700, 2017, "Intel", "C"),
  Hw("至强 Gold 6238", true, 13800, 2019, "Intel", "C"),
  Hw("R5-7500F", true, 14000, 2023, "AMD", "A"),
  Hw("至强 Gold 6150", true, 14000, 2017, "Intel", "C"),
  Hw("至强 Gold 6240", true, 14000, 2019, "Intel", "C"),
  Hw("至强 W-2195", true, 14000, 2017, "Intel", "B"),
  Hw("至强 Gold 6152", true, 14100, 2017, "Intel", "C"),
  Hw("至强 E5-2699 v4", true, 14200, 2016, "Intel", "B"),
  Hw("至强 Gold 6248", true, 14200, 2019, "Intel", "C"),
  Hw("至强 W-2275", true, 14200, 2019, "Intel", "B"),
  Hw("至强 Gold 6242", true, 14300, 2019, "Intel", "C"),
  Hw("至强 Gold 6154", true, 14400, 2017, "Intel", "C"),
  Hw("R5-7600", true, 14500, 2023, "AMD", "A"),
  Hw("R7-5800X3D", true, 14500, 2022, "AMD", "A"),
  Hw("至强 Gold 6244", true, 14500, 2019, "Intel", "C"),
  Hw("至强 Gold 6246", true, 14600, 2019, "Intel", "C"),
  Hw("至强 Gold 6250", true, 14700, 2019, "Intel", "C"),
  Hw("至强 Gold 6254", true, 14800, 2019, "Intel", "C"),
  Hw("i7-12700H", false, 15000, 2022, "Intel", "B"),
  Hw("至强 Gold 5318Y", true, 15000, 2021, "Intel", "C"),
  Hw("至强 Gold 5418Y", true, 15000, 2023, "Intel", "C"),
  Hw("至强 Gold 6252", true, 15000, 2019, "Intel", "C"),
  Hw("至强 Gold 6326", true, 15400, 2021, "Intel", "C"),
  Hw("至强 Gold 5320", true, 15800, 2021, "Intel", "C"),
  Hw("至强 W-3245", true, 15800, 2019, "Intel", "B"),
  Hw("至强 W-3335", true, 16300, 2021, "Intel", "C"),
  Hw("R5-9600X", true, 16500, 2024, "AMD", "A"),
  Hw("至强 Gold 6454", true, 16500, 2023, "Intel", "C"),
  Hw("至强 W-2295", true, 16500, 2019, "Intel", "B"),
  Hw("至强 Gold 6346", true, 17000, 2021, "Intel", "C"),
  Hw("R7-7800X3D", true, 17500, 2023, "AMD", "A"),
  Hw("i5-13400", true, 17500, 2023, "Intel", "A"),
  Hw("至强 Platinum 8168", true, 17500, 2017, "Intel", "C"),
  Hw("酷睿 Ultra 7 255H", false, 17500, 2025, "Intel", "B"),
  Hw("至强 Gold 6330", true, 17800, 2021, "Intel", "C"),
  Hw("至强 Gold 6338", true, 18500, 2021, "Intel", "C"),
  Hw("至强 Gold 6444Y", true, 18500, 2023, "Intel", "C"),
  Hw("至强 Platinum 8276", true, 18500, 2019, "Intel", "C"),
  Hw("至强 W-3265", true, 18600, 2019, "Intel", "B"),
  Hw("i5-14400F", true, 19000, 2024, "Intel", "A"),
  Hw("至强 Gold 6342", true, 19000, 2021, "Intel", "C"),
  Hw("至强 Gold 6430", true, 19500, 2023, "Intel", "C"),
  Hw("至强 Platinum 8180", true, 19500, 2017, "Intel", "C"),
  Hw("至强 Gold 6348", true, 19800, 2021, "Intel", "C"),
  Hw("至强 Gold 6442Y", true, 19800, 2023, "Intel", "C"),
  Hw("至强 W-3345", true, 19900, 2021, "Intel", "C"),
  Hw("R7-9800X3D", true, 20000, 2024, "AMD", "A"),
  Hw("至强 Gold 6448Y", true, 20000, 2023, "Intel", "C"),
  Hw("至强 W-3275", true, 20000, 2019, "Intel", "B"),
  Hw("酷睿 Ultra 9 285H", false, 20000, 2025, "Intel", "B"),
  Hw("锐龙 AI 9 365", false, 20000, 2024, "AMD", "B"),
  Hw("i7-13700HX", false, 21000, 2023, "Intel", "B"),
  Hw("至强 Platinum 8280", true, 21500, 2019, "Intel", "C"),
  Hw("至强 Platinum 8352Y", true, 21500, 2021, "Intel", "C"),
  Hw("至强 W5-2455X", true, 22000, 2023, "Intel", "C"),
  Hw("R7-9700X", true, 23000, 2024, "AMD", "A"),
  Hw("至强 Platinum 8360Y", true, 23000, 2021, "Intel", "C"),
  Hw("至强 W-3365", true, 23000, 2021, "Intel", "C"),
  Hw("锐龙 AI 9 HX 370", false, 23000, 2024, "AMD", "B"),
  Hw("i5-14600K", true, 24000, 2023, "Intel", "A"),
  Hw("i7-12700K", true, 24000, 2021, "Intel", "A"),
  Hw("至强 Gold 6458Q", true, 24000, 2023, "Intel", "C"),
  Hw("至强 Platinum 8380", true, 25000, 2021, "Intel", "C"),
  Hw("至强 W-3175X", true, 25500, 2018, "Intel", "B"),
  Hw("至强 W-3375", true, 25600, 2021, "Intel", "C"),
  Hw("至强 Platinum 8460Y+", true, 26000, 2023, "Intel", "C"),
  Hw("至强 W7-2475X", true, 27000, 2023, "Intel", "C"),
  Hw("酷睿 Ultra 5 245K", true, 28000, 2024, "Intel", "A"),
  Hw("i7-13700K", true, 30000, 2022, "Intel", "A"),
  Hw("至强 Platinum 8468", true, 30000, 2023, "Intel", "C"),
  Hw("至强 W7-2495X", true, 31000, 2023, "Intel", "C"),
  Hw("酷睿 Ultra 7 255HX", false, 32000, 2025, "Intel", "B"),
  Hw("R9-9900X", true, 33000, 2024, "AMD", "A"),
  Hw("至强 Platinum 8480+", true, 33000, 2023, "Intel", "C"),
  Hw("R9-7945HX", false, 34000, 2023, "AMD", "B"),
  Hw("酷睿 Ultra 7 265K", true, 36000, 2024, "Intel", "A"),
  Hw("R9-9955HX", false, 37000, 2025, "AMD", "B"),
  Hw("R9-7950X", true, 38000, 2022, "AMD", "A"),
  Hw("至强 W9-3495X", true, 38000, 2023, "Intel", "C"),
  Hw("酷睿 Ultra 9 275HX", false, 38000, 2025, "Intel", "B"),
  Hw("i9-13900K", true, 39000, 2022, "Intel", "A"),
  Hw("i9-14900K", true, 40000, 2023, "Intel", "A"),
  Hw("酷睿 Ultra 9 285K", true, 43000, 2024, "Intel", "A"),
  Hw("R9-9950X3D", true, 44000, 2025, "AMD", "A"),
  Hw("R9-9950X", true, 45000, 2024, "AMD", "A"),
];

const Color kBlue = Color(0xFF2F6FED);
const Color kOrange = Color(0xFFE07B1A);
const Map<String, Color> kBrandColor = {
  "NVIDIA": Color(0xFF4D8C1F),
  "AMD": Color(0xFFC8102E),
  "Intel": Color(0xFF0A6CD6),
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
    if (s < 20000) return "中端";
    if (s < 30000) return "中高";
    if (s < 42000) return "高端";
    return "旗舰";
  }
}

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
  bool gpuTab = true;
  String filter = "all"; // all / 台式 / 笔记本
  String brand = "all";
  String query = "";
  SortMode sort = SortMode.desc;
  final List<String> selected = [];

  List<Hw> get data => gpuTab ? kGpu : kCpu;
  int get maxScore => data.map((e) => e.score).reduce((a, b) => a > b ? a : b);
  List<String> get brands {
    final s = data.map((e) => e.brand).toSet().toList()..sort();
    return ["all", ...s];
  }

  List<Hw> get rows {
    final q = query.trim().toLowerCase();
    var out = data.where((e) {
      if (filter == "台式" && !e.desktop) return false;
      if (filter == "笔记本" && e.desktop) return false;
      if (brand != "all" && e.brand != brand) return false;
      if (q.isNotEmpty &&
          !e.name.toLowerCase().contains(q) &&
          !e.brand.toLowerCase().contains(q)) return false;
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

  void switchTab(bool gpu) {
    setState(() {
      gpuTab = gpu;
      brand = "all";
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
              child: Text("v1.5",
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
                child: Text("台式与笔记本同尺对比 · 点按最多 4 项看倍数",
                    style: TextStyle(fontSize: 12, color: Colors.black54)),
              ),
            ),
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 14),
              child: Column(
                children: [
                  _tabSwitch(),
                  const SizedBox(height: 10),
                  Row(
                    children: [
                      Expanded(
                        child: TextField(
                          onChanged: (v) => setState(() => query = v),
                          decoration: InputDecoration(
                            hintText: "搜索型号或厂商，如 9070 / AMD",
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
                      for (final f in const ["all", "台式", "笔记本"]) ...[
                        _chip(f),
                        const SizedBox(width: 8),
                      ],
                      const Spacer(),
                      Text("${list.length} 款",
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
              ),
            ),
            const SizedBox(height: 6),
            Expanded(
              child: list.isEmpty
                  ? const Center(
                      child: Text("没有匹配的型号",
                          style: TextStyle(color: Colors.black38)))
                  : ListView.separated(
                      padding: const EdgeInsets.fromLTRB(14, 4, 14, 12),
                      itemCount: list.length,
                      separatorBuilder: (_, __) =>
                          const Divider(height: 1, color: Color(0xFFE8ECF1)),
                      itemBuilder: (ctx, i) => _row(list[i]),
                    ),
            ),
            _compareBar(),
            Padding(
              padding: const EdgeInsets.fromLTRB(14, 6, 14, 10),
              child: Text(
                gpuTab
                    ? "跑分＝3DMark Time Spy 显卡分；色点＝厂商；A 多份评测互证 ±5%，B 公开平均 ±10–15%，C 按核心数×频率外推 ±20–30%"
                    : "跑分＝Cinebench R23 多核分（单路）；色点＝厂商；A 多份评测互证 ±5%，B 公开平均 ±10–15%，C 外推 ±20–30%（可扩展至强、至强 W 顶级）",
                style: const TextStyle(fontSize: 10.5, color: Colors.black38),
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _tabSwitch() {
    Widget seg(String label, bool gpu) {
      final on = gpuTab == gpu;
      return Expanded(
        child: GestureDetector(
          onTap: () => switchTab(gpu),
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
        seg("显卡 GPU", true),
        seg("处理器 CPU", false),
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
    final tier = tierOf(gpuTab, h.score);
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
