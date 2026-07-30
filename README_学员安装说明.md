# Windows 学员安装说明

本脚本用于《Python数据智能实战：从零基础到专题应用开发》课堂环境部署。

## 一键安装

1. 解压课程项目到本地目录，建议路径不要包含中文和空格，例如 `D:\water_python_course`。
2. 打开 Windows PowerShell。
3. 进入项目目录：

```powershell
cd D:\water_python_course
```

4. 允许本次窗口运行脚本：

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

5. 执行安装：

```powershell
.\student_setup\install_windows_python_env.ps1
```

## PyCharm 解释器选择

安装完成后，PyCharm 选择解释器：

```text
C:\Users\你的用户名\Miniconda3\envs\water-python\python.exe
```

## 课堂验证

在 PyCharm 中运行：

```text
teacher_code\00_environment_check.py
```

看到 Python、pandas、sklearn、matplotlib 版本号，即表示环境可用。
