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

## Полный запуск

Из корня после uv sync --locked выполните

```sh
uv run dvc repro
uv run dvc dag
uv run dvc status
uv run python -m src.experiments
uv run mlflow ui --backend-store-uri ./mlruns
```

В Windows для путей с кириллицей задайте в PowerShell $env:PYTHONUTF8="1". Интерфейс MLflow доступен на http://127.0.0.1:5000. Для проверки пересчёта поменяйте max_depth в params.yaml с 2 на 3 и повторите uv run dvc repro. Верните 2 и повторите запуск.

Хранилище localstore находится рядом с проектом в iris-dvc-store. На машине без этого хранилища используйте uv run dvc repro для загрузки из UCI. Для восстановления исторических данных из заполненного хранилища в отдельном клоне выполните git switch --detach data-v1 и uv run dvc pull, затем повторите для data-v2.

Для установки uv при наличии Python 3.12 выполните `python -m pip install uv`. На Windows для клонирования старых тегов данных добавьте к git clone параметр `-c core.autocrlf=false`, чтобы сохранить LF и контрольные суммы DVC. Для наполнения собственного localstore выполните `uv run dvc repro` и `uv run dvc push` на каждой версии данных. Локальное хранилище не передаётся вместе с Git.

## Отчёты

В отчётах 1, 2 и 4 приведены снимки отформатированных журналов реальных запусков. Пропущены служебные предупреждения uv и подсказки Git, скрыты личные пути. В отчёте 3 показан интерфейс MLflow.

- [ДЗ 1. Воспроизводимое обучение](reports/hw-1.md)

- [ДЗ 2. Восстановление данных](reports/hw-2.md)

- [ДЗ 3. Сравнение глубины дерева](reports/hw-3.md)

- [ДЗ 4. Проверка DVC Pipeline](reports/hw-4.md)
