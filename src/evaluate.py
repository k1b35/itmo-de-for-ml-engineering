import json
import pickle
from pathlib import Path

from src.train import score, split

_, xt, _, yt = split("data/prepared/iris.csv")
model = pickle.loads(Path("artifacts/model.pkl").read_bytes())
result = json.dumps(score(model, xt, yt), indent=2)
Path("artifacts/metrics.json").write_text(result)
print(result)
