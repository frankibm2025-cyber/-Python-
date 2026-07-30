"""第二讲：筛选有用特征列，构建 X 特征矩阵和 y 目标向量。"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
clean_path = ROOT / "outputs" / "water_quality_cleaned.csv"
if not clean_path.exists():
    raise FileNotFoundError("请先运行 teacher_code/05_data_cleaning.py 生成清洗后数据。")

df = pd.read_csv(clean_path)

features = ["进水COD", "进水氨氮", "进水SS", "进水流量", "进水pH", "进水温度"]
target_column = "出水COD"

X = df[features]
y = df[target_column]

print("特征列:", features)
print("预测目标:", target_column)
print(f"特征形状: {X.shape}, 目标形状: {y.shape}")
print("\nX 前5行：")
print(X.head())
print("\ny 前5行：")
print(y.head())
