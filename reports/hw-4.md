# Проверка DVC Pipeline

get_data → prepare → train → evaluate. Для оценки нужны подготовленные данные и модель.

1. При max_depth 3 обучение и оценка дали accuracy 0.8947.
2. Повторный dvc repro пропустил все четыре этапа.
3. При смене max_depth на 2 пересчитались только train и evaluate. Accuracy выросла до 0.9211. Затем dvc status подтвердил актуальность результатов.
