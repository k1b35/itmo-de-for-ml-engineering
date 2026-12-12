# Классификация ирисов

Определяем вид растения по четырём измерениям цветка. Источник — [UCI Iris](https://archive.ics.uci.edu/dataset/53/iris), R. Fisher, CC BY 4.0, файл iris.data. Данные не включены в Git.

Из корня проекта с Python 3.12 и uv выполните

```sh
uv sync --locked
uv run python -m src.get_data
uv run pre-commit install
uv run pre-commit run --all-files
uv run python -m src.train
```

Дерево решений обучается на 112 примерах. На оставшихся 38 измеряем accuracy и macro F1. Модель и метрики сохраняются в artifacts/model.pkl и artifacts/metrics.json.
