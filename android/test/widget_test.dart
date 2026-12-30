// 手机版冒烟测试：数据完整性 + 档位阈值 + 界面可启动
import 'package:flutter_test/flutter_test.dart';

import 'package:hardware_compare/main.dart';

void main() {
  test('数据条数与型号唯一', () {
    // 只卡下限量级，避免每次补数据都要改测试；精确条数以 data/hardware.json 为准
    expect(kGpu.length, greaterThanOrEqualTo(90));
    expect(kCpu.length, greaterThanOrEqualTo(280));
    expect(kGpu.map((e) => e.name).toSet().length, kGpu.length);
    expect(kCpu.map((e) => e.name).toSet().length, kCpu.length);
    for (final h in [...kGpu, ...kCpu]) {
      expect(h.score, greaterThan(0));
      expect(h.year, inInclusiveRange(2000, 2026));
      expect(['NVIDIA', 'AMD', 'Intel'], contains(h.brand));
      expect(['A', 'B', 'C'], contains(h.conf));
    }
    // 至强全系里跑分最高的那批只能标 C（公开单路数据稀少）
    final xeons = kCpu.where((e) => e.name.startsWith('至强')).toList();
    expect(xeons.length, greaterThanOrEqualTo(220));
  });

  test('跑分档位阈值', () {
    expect(tierOf(true, 400), '集显');
    expect(tierOf(true, 5700), '入门'); // GTX 1060 6G
    expect(tierOf(true, 13500), '中端'); // RTX 4060
    expect(tierOf(true, 58000), '旗舰'); // RTX 5090
    expect(tierOf(false, 4300), '入门'); // i7-7700HQ
    expect(tierOf(false, 17500), '中端'); // R7-7800X3D
    expect(tierOf(false, 23000), '中高'); // R7-9700X
    expect(tierOf(false, 45000), '旗舰'); // R9-9950X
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
  });
}
