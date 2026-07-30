"""第二讲：缺失值处理、前向填充、异常值删除、筛选与切片。"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_DIR / "water_quality_monitoring.csv")

print("原始数据行数:", len(df))
print("\n缺失值统计：")
print(df.isnull().sum())

# 计算均值并填充 COD 列缺失值。
cod_mean = df["COD"].mean()
df["COD"] = df["COD"].fillna(cod_mean)
print(f"\nCOD 均值填充完成，均值为: {cod_mean:.2f}")

# 针对时间序列数据，使用前向填充法修补缺失值。
df["监测流量"] = df["监测流量"].ffill()
print("监测流量前向填充完成，数据连续性已恢复。")

# 筛选 pH 值在合理范围内的数据。
df = df[(df["pH"] >= 6.5) & (df["pH"] <= 8.5)]
df = df.reset_index(drop=True)
print("异常 pH 清洗完成，有效数据量：{}条".format(len(df)))

# 按时间维度提取 2026 年 7 月 1 日的监测数据。
df_july1 = df[df["时间"].str.startswith("2026-07-01")]
print("\n2026-07-01 监测数据行数:", len(df_july1))

# 提取 A区 COD 超标记录。
high_cod = df[(df["COD"] > 50) & (df["站点"] == "A区")]
print("A区 COD 超标记录行数:", len(high_cod))
print(high_cod[["时间", "站点", "COD", "pH"]].head())

clean_path = OUTPUT_DIR / "water_quality_cleaned.csv"
df.to_csv(clean_path, index=False, encoding="utf-8-sig")
print("\n清洗后数据已保存:", clean_path)
