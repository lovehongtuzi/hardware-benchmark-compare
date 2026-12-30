// 手机版冒烟测试：数据完整性 + 档位阈值 + 界面可启动
import 'package:flutter_test/flutter_test.dart';

import 'package:hardware_compare/main.dart';

void main() {
  test('数据条数与型号唯一', () {
    // 只卡下限量级，避免每次补数据都要改测试；精确条数以 data/hardware.json 为准
    expect(kGpu.length, greaterThanOrEqualTo(115));
    expect(kCpu.length, greaterThanOrEqualTo(120));
    expect(kAi.length, greaterThanOrEqualTo(20));
    expect(kGpu.map((e) => e.name).toSet().length, kGpu.length);
    expect(kCpu.map((e) => e.name).toSet().length, kCpu.length);
    for (final h in [...kGpu, ...kCpu]) {
      expect(h.score, greaterThan(0));
      expect(h.year, inInclusiveRange(2000, 2026));
      expect(['NVIDIA', 'AMD', 'Intel', '华为'], contains(h.brand));
      expect(['A', 'B', 'C'], contains(h.conf));
      expect(h.tag.length, lessThanOrEqualTo(8));
    }
    // v2.1：至强只留常用款（并入总榜），冷门至强整表删除
    final xeons = kCpu.where((e) => e.name.startsWith('至强')).toList();
    expect(xeons.length, inInclusiveRange(20, 40));
    expect(xeons.where((e) => e.tag == '常用至强').length, xeons.length);
    expect(kCpu.where((e) => e.tag == '冷门至强').isEmpty, isTrue);
    // CPU 口径统一为 PassMark：不再出现 A 级实测
    expect(kCpu.where((e) => e.conf == 'A').isEmpty, isTrue);
    // 早年平台与特供卡必须存在
    expect(kCpu.where((e) => e.tag == '早年').length, greaterThanOrEqualTo(30));
    expect(kGpu.where((e) => e.tag == '老卡·折算').isNotEmpty, isTrue);
    expect(kGpu.where((e) => e.name.startsWith('RTX 5090D')).length, 2);
    expect(kGpu.where((e) => e.name == 'RTX 4090D').length, 1);
    // 魔改卡（第三方大显存改装）需单独标注
    expect(kGpu.where((e) => e.tag == '魔改').isNotEmpty, isTrue);
  });

  test('AI 算力卡数据合理', () {
    for (final a in kAi) {
      expect(a.tflops, greaterThan(0));
      expect(a.vram, greaterThan(0));
      expect(a.bw, greaterThan(0));
      expect(['数据中心', '工作站', '特供', '消费卡'], contains(a.kind));
      expect(['A', 'B', 'C'], contains(a.conf));
    }
    final byName = {for (final a in kAi) a.name: a};
    expect(byName['H100 SXM5']!.tflops, greaterThan(byName['A100 80G SXM']!.tflops));
    expect(byName['H200 SXM']!.vram, greaterThan(byName['H100 SXM5']!.vram));
    // 特供卡必须标注清楚
    expect(byName.containsKey('H20'), isTrue);
    expect(kAi.where((a) => a.kind == '特供').length, greaterThanOrEqualTo(4));
  });

  test('跑分档位阈值', () {
    expect(tierOf(true, 400), '集显');
    expect(tierOf(true, 5700), '入门'); // GTX 1060 6G
    expect(tierOf(true, 13500), '中端'); // RTX 4060
    expect(tierOf(true, 58000), '旗舰'); // RTX 5090
    expect(tierOf(false, 5900), '中低'); // 至强 E3-1225 v5
    expect(tierOf(false, 19445), '中端'); // i5-12400F
    expect(tierOf(false, 26312), '中高'); // R7-5700X3D
    expect(tierOf(false, 70128), '旗舰'); // R9-9950X3D
    expect(tierOf(false, 14909), '中端'); // 至强 E5-2680 v3
  });

  test('CPU 都带单线程分', () {
    expect(kCpu.every((e) => e.st > 0), isTrue);
    expect(kCpu.every((e) => e.st < e.score), isTrue);
    expect(kGpu.every((e) => e.st == 0), isTrue);
  });

  test('台式与笔记本同尺排序', () {
    final top = [...kGpu]..sort((a, b) => b.score.compareTo(a.score));
    expect(top.first.name, 'RTX 5090');
    expect(top.first.desktop, isTrue);
  });

  testWidgets('应用可启动并显示 GPU 榜首', (WidgetTester tester) async {
    await tester.pumpWidget(const HwApp());
    await tester.pump(const Duration(milliseconds: 300));
    expect(find.text('RTX 5090'), findsWidgets);
    expect(find.text('AI 卡'), findsOneWidget);
    expect(find.text('来源'), findsOneWidget);
    expect(kSources.length, greaterThanOrEqualTo(6));
    expect(kSources.first.url.startsWith('https://'), isTrue);
  });
}
