"""生成课堂演示数据。

数据字段严格围绕课件中的净水业务指标：
进水COD、进水氨氮、进水SS、进水流量、进水pH、进水温度、出水COD。
同时生成 PAC 加药量和离心机污泥含水率两个模板迁移场景数据。
"""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)

rng = np.random.default_rng(42)
rows = 240
time_index = pd.date_range("2026-07-01 00:00:00", periods=rows, freq="h")

in_cod = rng.normal(155, 24, rows).round(2)
in_nh3 = rng.normal(18, 3.2, rows).round(2)
in_ss = rng.normal(92, 18, rows).round(2)
flow = rng.normal(520, 70, rows).round(2)
ph = rng.normal(7.15, 0.28, rows).round(2)
temp = rng.normal(25.5, 2.0, rows).round(2)

out_cod = (
    0.22 * in_cod
    + 0.95 * in_nh3
    + 0.05 * in_ss
    - 0.02 * flow
    + 3.0 * abs(ph - 7.1)
    - 0.35 * (temp - 25)
    + rng.normal(0, 1.0, rows)
).round(2)
out_cod = np.clip(out_cod, 8, None)

df = pd.DataFrame(
    {
        "时间": time_index.strftime("%Y-%m-%d %H:%M:%S"),
        "站点": np.where(np.arange(rows) % 2 == 0, "A区", "B区"),
        "进水COD": in_cod,
        "进水氨氮": in_nh3,
        "进水SS": in_ss,
        "进水流量": flow,
        "进水pH": ph,
        "进水温度": temp,
        "出水COD": out_cod,
        "COD": out_cod,
        "监测流量": flow,
        "pH": ph,
    }
)

# 课堂清洗演示用：制造少量缺失值和异常 pH。
df.loc[[8, 29, 57], "COD"] = np.nan
df.loc[[15, 41], "监测流量"] = np.nan
df.loc[66, "pH"] = 5.9
df.loc[118, "pH"] = 9.1

water_csv = DATA_DIR / "water_quality_monitoring.csv"
water_xlsx = DATA_DIR / "water_quality_monitoring.xlsx"
df.to_csv(water_csv, index=False, encoding="utf-8-sig")
try:
    df.to_excel(water_xlsx, index=False)
    excel_status = str(water_xlsx)
except ImportError:
    excel_status = "未生成 Excel 文件：当前环境缺少 openpyxl，Windows 一键安装脚本会自动安装。"

pac = df[["进水COD", "进水氨氮", "进水SS", "进水流量", "进水pH", "进水温度"]].copy()
pac["PAC加药量"] = (
    0.06 * pac["进水COD"]
    + 0.13 * pac["进水SS"]
    + 0.035 * pac["进水流量"]
    + rng.normal(0, 0.35, rows)
).round(2)
pac.to_csv(DATA_DIR / "pac_dosing.csv", index=False, encoding="utf-8-sig")

sludge = pd.DataFrame(
    {
        "转速": rng.normal(2800, 160, rows).round(2),
        "进泥量": rng.normal(38, 5, rows).round(2),
        "进泥含固率": rng.normal(2.8, 0.4, rows).round(2),
        "絮凝剂投加量": rng.normal(4.5, 0.7, rows).round(2),
    }
)
sludge["污泥含水率"] = (
    88
    - 0.0035 * sludge["转速"]
    + 0.16 * sludge["进泥量"]
    - 1.6 * sludge["进泥含固率"]
    - 0.9 * sludge["絮凝剂投加量"]
    + rng.normal(0, 0.25, rows)
).round(2)
sludge.to_csv(DATA_DIR / "sludge_moisture.csv", index=False, encoding="utf-8-sig")

print("已生成课堂演示数据：")
print(water_csv)
print(excel_status)
print(DATA_DIR / "pac_dosing.csv")
print(DATA_DIR / "sludge_moisture.csv")
