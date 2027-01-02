// 手机版冒烟测试 v3.0：数据完整性 + 单核/多核口径 + 档位阈值 + 界面可启动
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:hardware_compare/main.dart';

void main() {
  test('数据条数与型号唯一', () {
    expect(kGpu.length, greaterThanOrEqualTo(534)); // v3.9.3：517→534（补录 17）
    expect(kCpu.length, greaterThanOrEqualTo(120));
    expect(kAi.length, greaterThanOrEqualTo(20));
    expect(kGpu.map((e) => e.name).toSet().length, kGpu.length);
    expect(kCpu.map((e) => e.name).toSet().length, kCpu.length);
    for (final h in kGpu) {
      // 待定行（公开源查不到 Time Spy 原始分）允许分数为 0
      expect(h.score, greaterThanOrEqualTo(0));
      if (h.tag != '待定') expect(h.score, greaterThan(0));
      if (h.tag == '待定') {
        expect(h.score, 0);
        expect(h.note.contains('待定'), isTrue);
      }
      if (h.tdp == 0) {
        // 核显无独立功耗；独显仅在备注说明源站缺失或为矿卡魔改时允许 0
        expect(
            h.name.contains('核显') || h.note.contains('功耗') || h.tag == '魔改',
            isTrue,
            reason: '${h.name} tdp=0 需为核显、备注说明缺失或魔改卡');
      } else {
        expect(h.tdp, greaterThan(0));
      }
      expect(h.year, inInclusiveRange(2000, 2026));
      expect(['NVIDIA', 'AMD', 'Intel', '华为'], contains(h.brand));
      if (!h.name.contains('核显')) {
        expect(h.vram, greaterThan(0));
        expect(h.bw, greaterThan(0));
      }
    }
    for (final h in kCpu) {
      expect(h.st, greaterThan(0));
      expect(h.mt, greaterThan(h.st));
      expect(h.cores, greaterThan(0));
      expect(h.tdp, greaterThan(0));
      expect(h.year, inInclusiveRange(2000, 2026));
      expect(h.tag.length, lessThanOrEqualTo(8));
    }
    // 至强只留常用款（并入总榜）
    final xeons = kCpu.where((e) => e.name.startsWith('至强')).toList();
    expect(xeons.length, inInclusiveRange(20, 40));
    expect(xeons.where((e) => e.tag == '常用至强').length, xeons.length);
    // 早年平台与特供卡必须存在
    expect(kCpu.where((e) => e.tag == '早年').length, greaterThanOrEqualTo(30));
    expect(kGpu.where((e) => e.name.startsWith('RTX 5090D')).length, 2);
    expect(kGpu.where((e) => e.name == 'RTX 4090D').length, 1);
    expect(kGpu.where((e) => e.name.contains('魔改')).isNotEmpty, isTrue);
    expect(kGpu.where((e) => e.tag == '专业卡').length, greaterThanOrEqualTo(100));
  });

  test('CPU 双榜口径：单核小于多核，且两榜排序不同', () {
    final bySt = [...kCpu]..sort((a, b) => b.st.compareTo(a.st));
    final byMt = [...kCpu]..sort((a, b) => b.mt.compareTo(a.mt));
    expect(bySt.first.name, isNot(equals(byMt.first.name)));
    // 老至强多核高、单核低：多核榜里应明显高于单核榜的名次
    final e5 = kCpu.firstWhere((e) => e.name == '至强 E5-2680 v3');
    final stRank = bySt.indexWhere((e) => e.name == e5.name);
    final mtRank = byMt.indexWhere((e) => e.name == e5.name);
    expect(mtRank, lessThan(stRank));
  });

  test('AI 算力卡数据合理', () {
    for (final a in kAi) {
      expect(a.tflops, greaterThan(0));
      expect(a.vram, greaterThan(0));
      expect(a.bw, greaterThan(0));
      expect(['数据中心', '工作站', '特供', '消费卡'], contains(a.kind));
    }
    final byName = {for (final a in kAi) a.name: a};
    expect(byName['H100 SXM5']!.tflops,
        greaterThan(byName['A100 80G SXM']!.tflops));
    expect(byName['H200 SXM']!.vram, greaterThan(byName['H100 SXM5']!.vram));
    expect(byName.containsKey('H20'), isTrue);
    expect(kAi.where((a) => a.kind == '特供').length, greaterThanOrEqualTo(4));
  });

  test('跑分档位阈值', () {
    expect(tierOf('gpu', 400), '集显/偏低');
    expect(tierOf('gpu', 5058), '入门'); // GTX 980 Ti 实测
    expect(tierOf('gpu', 7631), '入门'); // RTX 2060 实测
    expect(tierOf('gpu', 13595), '中低'); // RTX 4060 Ti
    expect(tierOf('gpu', 18157), '中端'); // RTX 4070 实测
    expect(tierOf('gpu', 49846), '旗舰'); // RTX 5090 实测
    expect(tierOf('cpu_st', 1412), '集显/偏低'); // i3-2100
    expect(tierOf('cpu_st', 3475), '中端'); // i5-12400F
    expect(tierOf('cpu_mt', 5948), '入门'); // 至强 E3-1225 v5
    expect(tierOf('cpu_mt', 19445), '中端'); // i5-12400F
    expect(tierOf('cpu_mt', 70128), '旗舰'); // R9-9950X3D
  });

  test('搜索归一化：连写 / 无空格 / 显存 / 备注 / 多关键词', () {
    final rx580 = kGpu.firstWhere((e) => e.name == 'RX 580 8G');
    final sp = kGpu.firstWhere((e) => e.name == 'RX 580 2048SP');
    expect(hwMatches(rx580, '5808g', true), isTrue);
    expect(hwMatches(rx580, 'rx580', true), isTrue);
    expect(hwMatches(rx580, '580 8g', true), isTrue);
    expect(hwMatches(rx580, '8GB', true), isTrue);
    expect(hwMatches(rx580, '矿卡', true), isTrue); // 命中备注
    expect(hwMatches(rx580, '256', true), isTrue); // 命中带宽
    expect(hwMatches(rx580, '185w', true), isTrue); // 命中功耗
    expect(hwMatches(rx580, '2017', true), isTrue); // 命中年份
    expect(hwMatches(rx580, '580 矿卡', true), isTrue); // 多关键词 AND
    expect(hwMatches(rx580, '580 16g', true), isFalse);
    expect(hwMatches(rx580, '不存在的型号xyz', true), isFalse);
    expect(hwMatches(rx580, '', true), isTrue);
    // RX 580 2048SP 已纠正为 4G
    expect(sp.vram, 4.0);
    expect(hwMatches(sp, '2048', true), isTrue);
    expect(hwMatches(sp, '4g', true), isTrue);
    expect(hwMatches(sp, '5808g', true), isFalse);
    final h100 = kAi.firstWhere((e) => e.name.contains('H100'));
    expect(aiMatches(h100, 'h100'), isTrue);
    expect(aiMatches(h100, h100.kind), isTrue);
    // v3.9.3：显卡分数 / 中文品牌 / 档位 / 带宽带单位 / 位宽 / 中文功耗
    expect(hwMatches(rx580, '4347', true), isTrue); // 显卡分数可直接搜
    expect(hwMatches(rx580, '超威', true), isTrue); // AMD 中文别名
    expect(hwMatches(rx580, '256gb/s', true), isTrue); // 带宽带单位
    expect(hwMatches(rx580, '256bit', true), isTrue); // 位宽单位
    expect(hwMatches(rx580, '185瓦', true), isTrue); // 中文功耗
    expect(hwMatches(rx580, '入门', true), isTrue); // RX580 8G=4347 入门档
    final d5090 = kGpu.firstWhere((e) => e.name == 'RTX 5090D');
    expect(hwMatches(d5090, '48052', true), isTrue);
    expect(hwMatches(d5090, '英伟达', true), isTrue);
    expect(hwMatches(d5090, '旗舰', true), isTrue);
    expect(hwMatches(d5090, '英特尔', true), isFalse); // 品牌别名不得误挂
    // CPU 产品线中文别名与多核分
    final r9 = kCpu.firstWhere((e) => e.name == 'R9-9950X3D');
    expect(hwMatches(r9, '锐龙', false), isTrue);
    expect(hwMatches(r9, '70128', false), isTrue);
    expect(hwMatches(r9, '酷睿', false), isFalse); // AMD 不挂酷睿
    final i5 = kCpu.firstWhere((e) => e.name == 'i5-12400F');
    expect(hwMatches(i5, '酷睿', false), isTrue);
  });

  testWidgets('界面能启动、连写搜索并切换分区', (tester) async {
    await tester.pumpWidget(const HwApp());
    expect(find.text(kAppVersion), findsOneWidget); // 角标版本号不得停留在旧号
    expect(find.text('显卡'), findsOneWidget);
    expect(find.text('单核'), findsOneWidget);
    expect(find.text('多核'), findsOneWidget);
    // v3.9.2：连写「5808g」也能搜到 RX 580 8G（旧版 0 结果）
    await tester.enterText(find.byType(TextField), '5808g');
    await tester.pumpAndSettle();
    expect(find.text('RX 580 8G'), findsOneWidget);
    await tester.enterText(find.byType(TextField), '');
    await tester.pumpAndSettle();
    await tester.tap(find.text('多核'));
    await tester.pumpAndSettle();
    await tester.tap(find.text('来源'));
    await tester.pumpAndSettle();
  });
}
