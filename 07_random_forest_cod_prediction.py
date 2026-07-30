"""第四讲：基于随机森林的出水 COD 预测完整流程。"""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
mpl_cache = ROOT / "outputs" / "mpl-cache"
mpl_cache.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("MPLCONFIGDIR", str(mpl_cache))

import joblib
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

OUTPUT_DIR = ROOT / "outputs"
MODEL_DIR = ROOT / "models"
OUTPUT_DIR.mkdir(exist_ok=True)
MODEL_DIR.mkdir(exist_ok=True)

plt.rcParams["font.sans-serif"] = [
    "Microsoft YaHei",
    "SimHei",
    "Arial Unicode MS",
    "PingFang SC",
    "DejaVu Sans",
]
plt.rcParams["axes.unicode_minus"] = False

clean_path = OUTPUT_DIR / "water_quality_cleaned.csv"
if not clean_path.exists():
    raise FileNotFoundError("请先运行 teacher_code/05_data_cleaning.py 生成清洗后数据。")

df = pd.read_csv(clean_path)

feature_names = ["进水COD", "进水氨氮", "进水SS", "进水流量", "进水pH", "进水温度"]
target_column = "出水COD"

X = df[feature_names]
y = df[target_column]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print(f"训练集样本: {X_train.shape[0]} | 测试集样本: {X_test.shape[0]}")

model = RandomForestRegressor(
    n_estimators=100,
    max_depth=10,
    random_state=42,
)

# RandomForestRegressor 的训练接口是 fit(X_train, y_train)。
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("模型预测前5个:", y_pred[:5].round(2))
print("真实数据前5个:", y_test.head().to_numpy().round(2))

mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print(f"MSE: {mse:.2f}, R方值: {r2:.2f}")

result = pd.DataFrame(
    {
        "真实出水COD": y_test.to_numpy(),
        "预测出水COD": y_pred.round(2),
    }
)
result_path = OUTPUT_DIR / "cod_prediction_result.csv"
result.to_csv(result_path, index=False, encoding="utf-8-sig")

plt.figure(figsize=(10, 6))
plt.plot(y_test.reset_index(drop=True), "r-", alpha=0.7, label="真实值")
plt.plot(y_pred, "g--", alpha=0.7, label="预测值")
plt.title("出水COD浓度趋势对比")
plt.xlabel("时间/样本序列")
plt.ylabel("COD (mg/L)")
plt.legend()
plt.grid(True)
plot_path = OUTPUT_DIR / "cod_prediction_plot.png"
plt.savefig(plot_path, dpi=150, bbox_inches="tight")
if "agg" not in plt.get_backend().lower():
    plt.show()
else:
    plt.close()

model_path = MODEL_DIR / "water_quality_model.pkl"
joblib.dump({"model": model, "features": feature_names}, model_path)
print("模型已保存:", model_path)
print("预测结果已保存:", result_path)
print("趋势图已保存:", plot_path)
