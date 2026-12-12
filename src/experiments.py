import subprocess
from pathlib import Path

import mlflow
from sklearn.tree import DecisionTreeClassifier

from src.train import score, split

mlflow.set_tracking_uri(Path("mlruns").resolve().as_uri())
mlflow.set_experiment("Iris")
commit = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
x, xt, y, yt = split("data/prepared/iris.csv")
for depth in (1, 2, 3):
    with mlflow.start_run(run_name=f"depth-{depth}"):
        params = dict(max_depth=depth, random_state=42)
        model = DecisionTreeClassifier(**params).fit(x, y)
        metrics = score(model, xt, yt)
        mlflow.log_params(params)
        mlflow.log_metrics(metrics)
        mlflow.set_tags({"data_version": "data-v2", "git_commit": commit})
        mlflow.sklearn.log_model(
            model,
            "model",
            input_example=x[:2],
            pip_requirements=["scikit-learn==" + __import__("sklearn").__version__],
        )
        print(depth, metrics)
