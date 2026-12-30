# 手机版（Flutter）

《硬件性能对照表》的 Android 前端，全部界面代码在 `lib/main.dart`，数据表由 `../tools/sync_data.py` 从 `../data/hardware.json` 生成（与桌面版同一份）。

```bash
flutter pub get
flutter build apk --release     # 产物：build/app/outputs/flutter-apk/app-release.apk
```

- Flutter 3.35+ / Dart 3.9+（开发环境：Flutter 3.50.4 / Dart 3.14.4）
- minSdk 24，targetSdk 36，ABI：arm64-v8a + armeabi-v7a + x86_64
- 版本号在 `pubspec.yaml` 的 `version: 1.4.0+5`（`+4` 是 versionCode）

## 改数据

不要直接改 `lib/main.dart` 里的 `kGpu` / `kCpu`，改仓库根目录的 `data/hardware.json`，然后：

```bash
python3 tools/sync_data.py
```
