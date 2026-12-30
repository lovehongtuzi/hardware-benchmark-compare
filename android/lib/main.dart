// 硬件性能对照 · 手机版 v1.3（跑分版）
// 台式与笔记本同尺对比：显卡＝3DMark Time Spy 显卡分，CPU＝Cinebench R23 多核分，
// 均为公开平均分近似值，受功耗墙/散热影响实际有 ±10% 浮动。
// 数据表 kGpu / kCpu 由 tools/sync_data.py 从 data/hardware.json 生成，请勿手工改动列表。
import 'package:flutter/material.dart';

class Hw {
  final String name;
  final bool desktop; // true=台式 false=笔记本
  final int score;
  final int year;
  final String brand;
  const Hw(this.name, this.desktop, this.score, this.year, this.brand);
}

const List<Hw> kGpu = [
  Hw("核显 UHD 620", false, 400, 2017, "Intel"),
  Hw("核显 Iris Xe 96EU", false, 1100, 2020, "Intel"),
  Hw("核显 Arc 4 核（Ultra 200S）", false, 1300, 2024, "Intel"),
  Hw("核显 Arc 130V", false, 2600, 2024, "Intel"),
  Hw("核显 Arc 140V", false, 3300, 2024, "Intel"),
  Hw("核显 Radeon 760M", false, 2300, 2023, "AMD"),
  Hw("核显 Radeon 780M", false, 3000, 2023, "AMD"),
  Hw("核显 Radeon 890M", false, 4000, 2024, "AMD"),
  Hw("核显 Radeon 8060S（Strix Halo）", false, 6500, 2025, "AMD"),
  Hw("GT 1030", true, 1500, 2017, "NVIDIA"),
  Hw("GTX 750 Ti", true, 2100, 2014, "NVIDIA"),
  Hw("GTX 950M", false, 1900, 2015, "NVIDIA"),
  Hw("GT 940MX GDDR5", false, 1500, 2016, "NVIDIA"),
  Hw("MX150 25W", false, 1900, 2017, "NVIDIA"),
  Hw("GTX 960M", false, 2100, 2015, "NVIDIA"),
  Hw("GTX 950", true, 2600, 2015, "NVIDIA"),
  Hw("GTX 960 4G", true, 3300, 2015, "NVIDIA"),
  Hw("GTX 1050 笔记本", false, 3100, 2017, "NVIDIA"),
  Hw("GTX 1050 2G", true, 3700, 2016, "NVIDIA"),
  Hw("GTX 1050 Ti 笔记本", false, 3800, 2017, "NVIDIA"),
  Hw("GTX 1050 Ti 4G", true, 4600, 2016, "NVIDIA"),
  Hw("GTX 1060 3G 笔记本", false, 4600, 2017, "NVIDIA"),
  Hw("GTX 1060 3G", true, 5100, 2016, "NVIDIA"),
  Hw("GTX 1060 6G 笔记本", false, 5000, 2017, "NVIDIA"),
  Hw("GTX 1060 6G", true, 5700, 2016, "NVIDIA"),
  Hw("GTX 1650 笔记本", false, 5500, 2019, "NVIDIA"),
  Hw("GTX 1650", true, 6300, 2019, "NVIDIA"),
  Hw("GTX 1660 Ti 笔记本", false, 7600, 2019, "NVIDIA"),
  Hw("GTX 1660", true, 7700, 2019, "NVIDIA"),
  Hw("GTX 1660 Super", true, 9000, 2019, "NVIDIA"),
  Hw("RTX 2060 笔记本", false, 8300, 2019, "NVIDIA"),
  Hw("RTX 2060", true, 10000, 2019, "NVIDIA"),
  Hw("RTX 3050 笔记本 95W", false, 7400, 2021, "NVIDIA"),
  Hw("RTX 3050 8G", true, 9600, 2022, "NVIDIA"),
  Hw("RTX 3060 笔记本 130W", false, 9600, 2021, "NVIDIA"),
  Hw("RTX 3060 12G", true, 11300, 2021, "NVIDIA"),
  Hw("RTX 3060 Ti", true, 14500, 2020, "NVIDIA"),
  Hw("RTX 3070 笔记本", false, 12500, 2021, "NVIDIA"),
  Hw("RTX 3070", true, 17000, 2020, "NVIDIA"),
  Hw("RTX 3080 10G", true, 21500, 2020, "NVIDIA"),
  Hw("RTX 3080 20G 魔改", true, 21500, 2020, "NVIDIA"),
  Hw("RTX 3090", true, 26000, 2020, "NVIDIA"),
  Hw("RTX 4060 笔记本 140W", false, 11500, 2023, "NVIDIA"),
  Hw("RTX 4060", true, 13500, 2023, "NVIDIA"),
  Hw("RTX 4060 Ti 8G", true, 16500, 2023, "NVIDIA"),
  Hw("RTX 4070 笔记本", false, 14000, 2023, "NVIDIA"),
  Hw("RTX 4070", true, 22000, 2023, "NVIDIA"),
  Hw("RTX 4070 Super", true, 26500, 2024, "NVIDIA"),
  Hw("RTX 4070 Ti", true, 28500, 2023, "NVIDIA"),
  Hw("RTX 4080 笔记本", false, 17500, 2023, "NVIDIA"),
  Hw("RTX 4080", true, 36500, 2022, "NVIDIA"),
  Hw("RTX 4090 笔记本", false, 20500, 2023, "NVIDIA"),
  Hw("RTX 4090", true, 46000, 2022, "NVIDIA"),
  Hw("RTX 5050 笔记本", false, 9500, 2025, "NVIDIA"),
  Hw("RTX 5050", true, 13000, 2025, "NVIDIA"),
  Hw("RTX 5060 笔记本", false, 13000, 2025, "NVIDIA"),
  Hw("RTX 5060", true, 16500, 2025, "NVIDIA"),
  Hw("RTX 5060 Ti 8G", true, 18500, 2025, "NVIDIA"),
  Hw("RTX 5060 Ti 16G", true, 19000, 2025, "NVIDIA"),
  Hw("RTX 5070 笔记本", false, 15500, 2025, "NVIDIA"),
  Hw("RTX 5070", true, 26000, 2025, "NVIDIA"),
  Hw("RTX 5070 Ti 笔记本", false, 18500, 2025, "NVIDIA"),
  Hw("RTX 5070 Ti", true, 33000, 2025, "NVIDIA"),
  Hw("RTX 5080 笔记本", false, 19500, 2025, "NVIDIA"),
  Hw("RTX 5080", true, 40000, 2025, "NVIDIA"),
  Hw("RTX 5090 笔记本", false, 25600, 2025, "NVIDIA"),
  Hw("RTX 5090", true, 58000, 2025, "NVIDIA"),
  Hw("RX 6600", true, 10000, 2021, "AMD"),
  Hw("RX 6650 XT", true, 12000, 2022, "AMD"),
  Hw("RX 6700 XT", true, 13500, 2021, "AMD"),
  Hw("RX 6750 XT", true, 14500, 2022, "AMD"),
  Hw("RX 6800", true, 17500, 2020, "AMD"),
  Hw("RX 6800 XT", true, 19500, 2020, "AMD"),
  Hw("RX 6900 XT", true, 21500, 2020, "AMD"),
  Hw("RX 6950 XT", true, 22500, 2022, "AMD"),
  Hw("RX 7600", true, 11000, 2023, "AMD"),
  Hw("RX 7700 XT", true, 16000, 2023, "AMD"),
  Hw("RX 7800 XT", true, 19000, 2023, "AMD"),
  Hw("RX 7900 GRE", true, 21000, 2024, "AMD"),
  Hw("RX 7900 XT", true, 25000, 2022, "AMD"),
  Hw("RX 7900 XTX", true, 29000, 2022, "AMD"),
  Hw("RX 9060", true, 14000, 2025, "AMD"),
  Hw("RX 9060 XT 16G", true, 16000, 2025, "AMD"),
  Hw("RX 9070 GRE", true, 25500, 2025, "AMD"),
  Hw("RX 9070", true, 27500, 2025, "AMD"),
  Hw("RX 9070 XT", true, 30000, 2025, "AMD"),
  Hw("Arc A380", true, 4600, 2022, "Intel"),
  Hw("Arc A580", true, 6500, 2023, "Intel"),
  Hw("Arc A750", true, 7500, 2022, "Intel"),
  Hw("Arc A770 16G", true, 8300, 2022, "Intel"),
  Hw("Arc B570", true, 9000, 2025, "Intel"),
  Hw("Arc B580", true, 10000, 2025, "Intel"),
];

const List<Hw> kCpu = [
  Hw("奔腾 G5400", true, 2000, 2018, "Intel"),
  Hw("i5-7200U", false, 1900, 2016, "Intel"),
  Hw("至强 E3-1225 v5", true, 3400, 2015, "Intel"),
  Hw("i5-6300HQ", false, 3100, 2015, "Intel"),
  Hw("i3-8100", true, 3300, 2017, "Intel"),
  Hw("i5-7300HQ", false, 3300, 2017, "Intel"),
  Hw("i7-4720HQ", false, 3400, 2015, "Intel"),
  Hw("i5-8250U", false, 2800, 2017, "Intel"),
  Hw("i7-6700HQ", false, 4000, 2015, "Intel"),
  Hw("i7-6820HQ", false, 4200, 2015, "Intel"),
  Hw("i7-7700HQ", false, 4300, 2017, "Intel"),
  Hw("i5-8300H", false, 4600, 2018, "Intel"),
  Hw("i7-7820HK", false, 5000, 2017, "Intel"),
  Hw("i5-10300H", false, 5300, 2020, "Intel"),
  Hw("i7-8750H", false, 7800, 2018, "Intel"),
  Hw("i5-10400F", true, 8000, 2020, "Intel"),
  Hw("i7-10875H", false, 9500, 2020, "Intel"),
  Hw("i7-11800H", false, 12000, 2021, "Intel"),
  Hw("i5-12400", true, 12500, 2022, "Intel"),
  Hw("i7-12700H", false, 15000, 2022, "Intel"),
  Hw("i7-13620H", false, 13500, 2023, "Intel"),
  Hw("i7-13700HX", false, 21000, 2023, "Intel"),
  Hw("i5-13400", true, 17500, 2023, "Intel"),
  Hw("i5-14400F", true, 19000, 2024, "Intel"),
  Hw("i7-12700K", true, 24000, 2021, "Intel"),
  Hw("i5-14600K", true, 24000, 2023, "Intel"),
  Hw("i7-13700K", true, 30000, 2022, "Intel"),
  Hw("i9-13900K", true, 39000, 2022, "Intel"),
  Hw("i9-14900K", true, 40000, 2023, "Intel"),
  Hw("酷睿 Ultra 7 258V", false, 11000, 2024, "Intel"),
  Hw("酷睿 Ultra 9 288V", false, 11500, 2024, "Intel"),
  Hw("酷睿 Ultra 7 255H", false, 17500, 2025, "Intel"),
  Hw("酷睿 Ultra 9 285H", false, 20000, 2025, "Intel"),
  Hw("酷睿 Ultra 7 255HX", false, 32000, 2025, "Intel"),
  Hw("酷睿 Ultra 9 275HX", false, 38000, 2025, "Intel"),
  Hw("酷睿 Ultra 5 245K", true, 28000, 2024, "Intel"),
  Hw("酷睿 Ultra 7 265K", true, 36000, 2024, "Intel"),
  Hw("酷睿 Ultra 9 285K", true, 43000, 2024, "Intel"),
  Hw("R5-4500U", false, 4000, 2020, "AMD"),
  Hw("R5-5500U", false, 5000, 2021, "AMD"),
  Hw("R5-5600", true, 11000, 2022, "AMD"),
  Hw("R7-5800H", false, 12000, 2021, "AMD"),
  Hw("R7-6800H", false, 12500, 2022, "AMD"),
  Hw("R7-5800X3D", true, 14500, 2022, "AMD"),
  Hw("R5-7500F", true, 14000, 2023, "AMD"),
  Hw("R5-7600", true, 14500, 2023, "AMD"),
  Hw("R7-7800X3D", true, 17500, 2023, "AMD"),
  Hw("R9-7945HX", false, 34000, 2023, "AMD"),
  Hw("R9-7950X", true, 38000, 2022, "AMD"),
  Hw("R7-5700X3D", true, 13500, 2024, "AMD"),
  Hw("R5-9600X", true, 16500, 2024, "AMD"),
  Hw("R7-9700X", true, 23000, 2024, "AMD"),
  Hw("R9-9900X", true, 33000, 2024, "AMD"),
  Hw("R9-9950X", true, 45000, 2024, "AMD"),
  Hw("R7-9800X3D", true, 20000, 2024, "AMD"),
  Hw("R9-9950X3D", true, 44000, 2025, "AMD"),
  Hw("锐龙 AI 9 365", false, 20000, 2024, "AMD"),
  Hw("锐龙 AI 9 HX 370", false, 23000, 2024, "AMD"),
  Hw("R9-9955HX", false, 37000, 2025, "AMD"),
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
              child: Text("v1.3",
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
                    ? "跑分＝3DMark Time Spy 显卡分（公开平均分近似值）；实际受功耗/散热影响约 ±10%；色点＝厂商"
                    : "跑分＝Cinebench R23 多核分（公开平均分近似值）；低压 U 受功耗墙影响明显；色点＝厂商",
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
