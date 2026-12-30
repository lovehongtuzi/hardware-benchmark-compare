# 把桌面版打包成单文件 exe（Windows PowerShell）
# 依赖：pip install pyinstaller
# 注意：必须用「带 Tcl/Tk 的 Python」打包，否则 exe 启动即报
#       _tkinter.TclError: Can't find a usable init.tcl（精简/嵌入式 Python 常见）
$ErrorActionPreference = 'Stop'

$root = Split-Path -Parent $PSScriptRoot
$src  = Join-Path $root 'desktop\hardware_compare.py'
$out  = Join-Path $root 'desktop\dist'

if (-not (Test-Path $src)) { throw "找不到源码：$src" }

# 选一个 tkinter 能正常初始化的解释器：优先 py -3.11，其次常见安装路径，最后 PATH 里的 python
$cands = @(
    @{ exe = 'py';                                                          args = @('-3.11') },
    @{ exe = (Join-Path $env:LOCALAPPDATA 'Programs\Python\Python311\python.exe'); args = @() },
    @{ exe = 'python';                                                      args = @() }
)
$pyExe = $null
$pyArgs = @()
foreach ($c in $cands) {
    if ((Get-Command $c.exe -ErrorAction SilentlyContinue) -or (Test-Path $c.exe)) {
        & $c.exe @($c.args) -c "import tkinter;tkinter.Tcl().eval('info patchlevel')" 2>$null | Out-Null
        if ($LASTEXITCODE -eq 0) { $pyExe = $c.exe; $pyArgs = $c.args; break }
    }
}
if (-not $pyExe) { throw '没找到带 Tcl/Tk 的 Python，请先安装官方 Python 3.11+（python.org 版本）' }
Write-Host "使用解释器：$pyExe $($pyArgs -join ' ')"

& $pyExe @pyArgs -m PyInstaller --noconfirm --clean --onefile --windowed `
    --name hardware_compare `
    --distpath $out `
    --workpath (Join-Path $root 'desktop\build') `
    --specpath (Join-Path $root 'desktop\build') `
    $src

Write-Host "完成：$(Join-Path $out 'hardware_compare.exe')"
