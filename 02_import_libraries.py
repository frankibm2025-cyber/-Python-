"""第一讲：核心算法库导入。"""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
mpl_cache = ROOT / "outputs" / "mpl-cache"
mpl_cache.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("MPLCONFIGDIR", str(mpl_cache))

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

print("pandas 别名 pd 已导入:", pd.__name__)
print("matplotlib.pyplot 别名 plt 已导入:", plt.__name__)
print("随机森林回归模型已导入:", RandomForestRegressor.__name__)
