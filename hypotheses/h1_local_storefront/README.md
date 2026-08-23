# H1. Локализованный вход в магазин

## Проблема

Единая витрина не учитывает язык, валюту, доступность доставки и особенности спроса конкретного рынка. В данных виден международный спрос, но большая часть оборота сконцентрирована в США, Канаде и Индии.

## Гипотеза

Если для пользователей выбранной страны показать локализованную посадочную страницу, доступный ассортимент и релевантные рекомендации, то session purchase conversion вырастет.

## A/B-дизайн

| Элемент | Определение |
|---|---|
| Рандомизация | Сессия или стабильный пользователь внутри одной страны |
| Контроль | Общая витрина |
| Тест | Локальный landing, валюта, availability и мягкая подборка |
| Primary metric | `sessions with order / exposed sessions` |
| Secondary | Revenue per session, AOV, checkout start rate |
| Guardrails | Contribution margin, out-of-stock, latency, ошибки оплаты |
| Критерий | Рост primary metric без ухудшения margin per session |

## Данные и ограничения

- `data/country_baseline.csv` — заказы, покупатели, оборот и AOV по странам.
- `data/power_scenarios.csv` — сценарная оценка размера выборки.
- `h1_local_storefront_ab_test.ipynb` — baseline, выбор рынка и дизайн теста.

В текущих витринах нет session denominator, availability и unit economics по странам. Поэтому baseline conversion в power analysis является сценарием, а не измеренной метрикой.
