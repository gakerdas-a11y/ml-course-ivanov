# Module 3 — Customer Churn: ансамблевые методы

## Содержание
- `notebook.ipynb` — отчёт из 14 разделов
- `data/` — описание данных и скрипт загрузки Telco Customer Churn
- `models/` — модели, препроцессор, метрики и список признаков создаются при запуске
- `examples/` — EDA, ROC, feature importance и SHAP-графики создаются при запуске

## Запуск
Из этой папки выполните `pip install -r requirements.txt`, затем `python data/download_data.py`
(или положите `telco_churn.csv` в `data/`) и запустите ноутбук сверху вниз.

Дополнительные зависимости: XGBoost, LightGBM, CatBoost, Optuna и SHAP.
