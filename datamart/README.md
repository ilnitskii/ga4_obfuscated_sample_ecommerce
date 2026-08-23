# Аналитические витрины

CSV-витрины отделяют тяжёлую обработку сырого GA4 от продуктового анализа. Каждая витрина имеет явный grain и используется как единый источник метрик в notebooks и проверке репозитория.

| Витрина | Grain | Назначение |
|---|---|---|
| `mart_transactions.csv` | заказ | Заказы, оборот, AOV, покупатели и repeat-покупки |
| `mart_purchase_items.csv` | заказ × товарная строка | Units, item revenue, категории и ассортимент |
| `mart_purchase_events.csv` | purchase event | QA покупок до дедупликации |
| `mart_user_funnel.csv` | шаг воронки | Последовательная user-level funnel |
| `mart_funnel_events.csv` | шаг событийной воронки | Event counts, user/session context и event-count ratios |
| `mart_daily_kpis.csv` | день | Динамика трафика, заказов и оборота |
| `mart_user_segments.csv` | пользователь | Сегменты, частота визитов и eligibility |
| `mart_products.csv` | проданный SKU | Продажи, оборот и Pareto |
| `mart_channel_device.csv` | source × medium × device | Канальные и device-срезы |

Полный контракт витрин — в `mart_catalog.csv`.

`../scripts/enrich_cart_metrics.py` воспроизводимо добавляет `add_to_cart_events` и собирает `mart_funnel_events.csv` из локального сырого CSV.
