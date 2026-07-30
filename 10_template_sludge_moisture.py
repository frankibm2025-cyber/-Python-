"""模板迁移场景2：离心机污泥含水率预测。"""

from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"

df = pd.read_csv(DATA_DIR / "sludge_moisture.csv")

features = ["转速", "进泥量", "进泥含固率", "絮凝剂投加量"]
target = "污泥含水率"

X = df[features]
y = df[target]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print("离心机污泥含水率预测迁移完成")
print(f"MSE: {mean_squared_error(y_test, y_pred):.2f}")
print(f"R方值: {r2_score(y_test, y_pred):.2f}")
