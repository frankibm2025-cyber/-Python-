"""模板迁移场景1：PAC 加药量智能预测。"""

from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"

df = pd.read_csv(DATA_DIR / "pac_dosing.csv")

features = ["进水COD", "进水氨氮", "进水SS", "进水流量", "进水pH", "进水温度"]
target = "PAC加药量"

X = df[features]
y = df[target]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print("PAC 加药量预测迁移完成")
print(f"MSE: {mean_squared_error(y_test, y_pred):.2f}")
print(f"R方值: {r2_score(y_test, y_pred):.2f}")
