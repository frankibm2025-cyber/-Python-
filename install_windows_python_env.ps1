# 净水公司 Python 数据智能实战 - Windows 学员一键环境部署脚本
# 使用方式：
# 1. 右键 PowerShell，选择“以管理员身份运行”或普通运行均可。
# 2. 执行：Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
# 3. 执行：.\install_windows_python_env.ps1

param(
    [string]$EnvName = "water-python",
    [string]$PythonVersion = "3.11",
    [switch]$LaunchNotebook
)

$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$InstallerDir = Join-Path $ProjectRoot "student_setup\installers"
$MinicondaUrl = "https://repo.anaconda.com/miniconda/Miniconda3-latest-Windows-x86_64.exe"
$MinicondaInstaller = Join-Path $InstallerDir "Miniconda3-latest-Windows-x86_64.exe"
$MinicondaHome = Join-Path $env:USERPROFILE "Miniconda3"
$CondaBat = Join-Path $MinicondaHome "condabin\conda.bat"

function Write-Step($Message) {
    Write-Host ""
    Write-Host "==> $Message" -ForegroundColor Cyan
}

function Test-Command($Command) {
    $null -ne (Get-Command $Command -ErrorAction SilentlyContinue)
}

function Invoke-Conda {
    param(
        [Parameter(ValueFromRemainingArguments = $true)]
        [string[]]$Arguments
    )
    & $CondaBat @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "conda 命令执行失败：$($Arguments -join ' ')"
    }
}

Write-Step "检测 Windows 系统与现有 Python/Conda 环境"
Write-Host "当前用户：$env:USERNAME"
Write-Host "项目目录：$ProjectRoot"

$HasPython = Test-Command "python"
$HasConda = Test-Command "conda"

if ($HasPython) {
    Write-Host "已检测到 Python：$(python --version)" -ForegroundColor Green
} else {
    Write-Host "未检测到可用 Python。"
}

if ($HasConda) {
    Write-Host "已检测到 Conda：$(conda --version)" -ForegroundColor Green
    $CondaBat = "conda"
} else {
    Write-Host "未检测到 Conda，将准备安装 Miniconda。"
}

if (-not $HasConda) {
    Write-Step "准备 Miniconda 安装包"
    if (-not (Test-Path $InstallerDir)) {
        New-Item -ItemType Directory -Path $InstallerDir | Out-Null
    }

    if (-not (Test-Path $MinicondaInstaller)) {
        Write-Host "正在下载 Miniconda 安装包，课堂网络较慢时可提前把安装包放到：$MinicondaInstaller"
        Invoke-WebRequest -Uri $MinicondaUrl -OutFile $MinicondaInstaller
    } else {
        Write-Host "已找到本地安装包：$MinicondaInstaller" -ForegroundColor Green
    }

    Write-Step "为当前用户静默安装 Miniconda"
    Start-Process -FilePath $MinicondaInstaller -ArgumentList "/InstallationType=JustMe", "/RegisterPython=1", "/S", "/D=$MinicondaHome" -Wait

    if (-not (Test-Path $CondaBat)) {
        throw "Miniconda 安装后未找到 conda.bat，请检查安装日志或磁盘权限。"
    }
}

Write-Step "创建或更新课程虚拟环境：$EnvName"
$ExistingEnvs = & $CondaBat env list
if ($ExistingEnvs -match "^\s*$EnvName\s") {
    Write-Host "环境 $EnvName 已存在，将更新核心依赖。"
} else {
    Invoke-Conda "create" "-y" "-n" $EnvName "python=$PythonVersion"
}

Invoke-Conda "install" "-y" "-n" $EnvName "pandas" "scikit-learn" "matplotlib" "joblib" "openpyxl" "jupyter" "notebook"

Write-Step "验证课程环境"
& $CondaBat run -n $EnvName python -c "import sys, pandas, sklearn, matplotlib, joblib, openpyxl; print('Python:', sys.version.split()[0]); print('pandas:', pandas.__version__); print('sklearn:', sklearn.__version__); print('matplotlib:', matplotlib.__version__)"
if ($LASTEXITCODE -ne 0) {
    throw "环境验证失败，请把上方错误截图发给讲师。"
}

$EnvPython = & $CondaBat run -n $EnvName python -c "import sys; print(sys.executable)"
if ($LASTEXITCODE -ne 0 -or [string]::IsNullOrWhiteSpace($EnvPython)) {
    $EnvPython = Join-Path $MinicondaHome "envs\$EnvName\python.exe"
}

Write-Step "生成 PyCharm 配置提示"
Write-Host "PyCharm 解释器请选择：$EnvPython" -ForegroundColor Yellow
Write-Host "课堂项目目录请选择：$ProjectRoot" -ForegroundColor Yellow
Write-Host "命令行进入环境：conda activate $EnvName" -ForegroundColor Yellow

if ($LaunchNotebook) {
    Write-Step "启动 Jupyter Notebook"
    & $CondaBat run -n $EnvName jupyter notebook $ProjectRoot
}

Write-Host ""
Write-Host "Python 课堂环境部署完成。" -ForegroundColor Green
