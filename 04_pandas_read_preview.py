"""第二讲：Pandas 读取 Excel/CSV，并查看头部、尾部和统计特征。"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"

csv_path = DATA_DIR / "water_quality_monitoring.csv"
excel_path = DATA_DIR / "water_quality_monitoring.xlsx"

if not csv_path.exists():
    raise FileNotFoundError("请先运行 teacher_code/03_create_demo_data.py 生成课堂数据。")

df_csv = pd.read_csv(csv_path)

print("CSV 前5行：")
print(df_csv.head())

if excel_path.exists():
    try:
        df_excel = pd.read_excel(excel_path)
        print("\nExcel 前5行：")
        print(df_excel.head())
    except ImportError:
        print("\n当前环境缺少 openpyxl，暂时跳过 Excel 读取演示。")
        print("Windows 一键安装脚本会自动安装 openpyxl，课堂完整环境可直接读取 Excel。")
else:
    print("\n未找到 Excel 文件。请先运行 03_create_demo_data.py，并确认环境已安装 openpyxl。")

print("\n查看前10行：")
print(df_csv.head(10))

print("\n查看最后3行：")
print(df_csv.tail(3))

print("\n数值型特征统计概览：")
stats_summary = df_csv.describe()
print(stats_summary)
