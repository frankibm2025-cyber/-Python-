"""第四讲：加载保存的模型，输入实时监测数据并预测出水 COD。"""

from pathlib import Path

import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
model_path = ROOT / "models" / "water_quality_model.pkl"
if not model_path.exists():
    raise FileNotFoundError("请先运行 teacher_code/07_random_forest_cod_prediction.py 保存模型。")

bundle = joblib.load(model_path)
model = bundle["model"]
features = bundle["features"]

new_data = pd.DataFrame(
    {
        "进水COD": [145.0],
        "进水氨氮": [16.5],
        "进水SS": [88.0],
        "进水流量": [500.0],
        "进水pH": [7.2],
        "进水温度": [25.0],
    }
)

pred = model.predict(new_data[features])
print("实时监测输入：")
print(new_data)
print(f"预测出水COD浓度: {pred[0]:.2f} mg/L")
