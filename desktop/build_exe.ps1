# 把桌面版打包成单文件 exe（Windows PowerShell）
# 依赖：pip install pyinstaller
$ErrorActionPreference = 'Stop'

$root = Split-Path -Parent $PSScriptRoot
$src  = Join-Path $root 'desktop\hardware_compare.py'
$out  = Join-Path $root 'desktop\dist'

if (-not (Test-Path $src)) { throw "找不到源码：$src" }

python -m PyInstaller --noconfirm --clean --onefile --windowed `
    --name hardware_compare `
    --distpath $out `
    --workpath (Join-Path $root 'desktop\build') `
    --specpath (Join-Path $root 'desktop\build') `
    $src

Write-Host "完成：$(Join-Path $out 'hardware_compare.exe')"
