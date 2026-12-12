import json
import pickle
import sys
from pathlib import Path

import numpy as np
import yaml
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


def split(path):
    rows = np.loadtxt(path, delimiter=",", dtype=str)
    return train_test_split(
        rows[:, :-1].astype(float),
        rows[:, -1],
        test_size=0.25,
        random_state=42,
        stratify=rows[:, -1],
    )


def score(model, x, y):
    pred = model.predict(x)
    return dict(
        accuracy=accuracy_score(y, pred), macro_f1=f1_score(y, pred, average="macro")
    )


if __name__ == "__main__":
    x, xt, y, yt = split(
        "data/prepared/iris.csv" if "--pipeline" in sys.argv else "data/raw/iris.csv"
    )
    model = DecisionTreeClassifier(
        max_depth=yaml.safe_load(Path("params.yaml").read_text())["max_depth"],
        random_state=42,
    ).fit(x, y)
    out = Path("artifacts")
    out.mkdir(exist_ok=True)
    (out / "model.pkl").write_bytes(pickle.dumps(model))
    if "--pipeline" in sys.argv:
        sys.exit(0)
    result = json.dumps(score(model, xt, yt), indent=2)
    (out / "metrics.json").write_text(result)
    print(result)
