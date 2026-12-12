import sys
from pathlib import Path

import numpy as np

rows = np.loadtxt("data/raw/iris.csv", delimiter=",", dtype=str)
if sys.argv[1] == "v1":
    rows = rows[:, 2:]
elif sys.argv[1] != "v2":
    raise ValueError("Expected v1 or v2")
Path("data/prepared").mkdir(exist_ok=True)
np.savetxt("data/prepared/iris.csv", rows, delimiter=",", fmt="%s")
print(rows.shape)
