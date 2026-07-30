"""课堂开始前的环境检查。"""

import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
mpl_cache = ROOT / "outputs" / "mpl-cache"
mpl_cache.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("MPLCONFIGDIR", str(mpl_cache))

import joblib
import matplotlib
import pandas as pd
import sklearn

print("Python:", sys.version)
print("pandas:", pd.__version__)
print("scikit-learn:", sklearn.__version__)
print("matplotlib:", matplotlib.__version__)
print("joblib:", joblib.__version__)
print("环境检查完成，可以开始课堂代码演示。")
