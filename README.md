# Product Analytics: Google Merchandise Store

Продуктовый анализ ecommerce-логов Google Merchandise Store за ноябрь 2020 года. Проект проходит полный аналитический цикл: исследование сырых GA4-событий, подготовка витрин, анализ продукта, формирование инсайтов, проверка продуктовых гипотез и дизайн A/B-тестов.

- [Yandex DataLens — основной дашборд](https://datalens.yandex/hc6m2ilh4kwg0)
- [Google Slides — презентация защиты](https://docs.google.com/presentation/d/1XsDeeqi29tBQAbX47xA8e3vxXRCt-dn7tpIC2wo-zIc/edit?slide=id.g3f83b944592_3_12&pli=1#slide=id.g3f83b944592_3_12)
- [Постановка задачи](task.md)

## Цель проекта

Понять состояние продукта и основные точки роста магазина на основе обфусцированной GA4-выгрузки:

- определить корректные правила расчёта ecommerce-метрик;
- построить аналитические витрины и dashboard;
- исследовать воронку, пользователей, ассортимент, каналы, устройства и географию;
- сформулировать продуктовые инсайты;
- перевести наблюдения в проверяемые гипотезы и дизайн экспериментов.

## Данные

- Продукт: Google Merchandise Store, WEB.
- Период: 1–30 ноября 2020 года.
- Объём: 79 421 пользователь, около 1,47 млн событий.
- Основные сущности: события, пользователи, сессии, транзакции и товарные строки.
- Сырой файл: `data/ga4_november_2020.csv` — локальный, не публикуется из-за размера.
- Публикуемые данные: готовые CSV-витрины в [`datamart/`](datamart/).

## Аналитический процесс

### 1. EDA

[`eda/`](eda/) содержит первичное исследование схемы и качества данных: разбор `event_params` и `items`, проверку ecommerce-событий, дедупликацию заказов и правила построения воронки.

### 2. Аналитические витрины

[`datamart/`](datamart/) содержит воспроизводимые витрины с явным grain для заказов, товарных строк, пользователей, продуктовой воронки, дневных KPI, каналов, устройств и ассортимента. Контракт витрин описан в [`mart_catalog.csv`](datamart/mart_catalog.csv).

### 3. Продуктовый анализ

[`analysis/`](analysis/) содержит семь выполненных notebooks:

| Notebook | Направление |
|---|---|
| [`00_product_health.ipynb`](analysis/00_product_health.ipynb) | KPI продукта, динамика и сквозная воронка |
| [`01_funnel_channels_devices.ipynb`](analysis/01_funnel_channels_devices.ipynb) | Воронка, каналы и устройства |
| [`02_user_segments_retention.ipynb`](analysis/02_user_segments_retention.ipynb) | Пользовательские сегменты и удержание |
| [`03_products_assortment.ipynb`](analysis/03_products_assortment.ipynb) | Товары, категории и Pareto |
| [`04_geography_markets.ipynb`](analysis/04_geography_markets.ipynb) | География и рынки |
| [`05_recommendations_ab_tests.ipynb`](analysis/05_recommendations_ab_tests.ipynb) | Синтез наблюдений и backlog экспериментов |
| [`06_executive_dashboard.ipynb`](analysis/06_executive_dashboard.ipynb) | Executive dashboard |

### 4. Инсайты

[`insights/`](insights/) содержит два уровня выводов:

- [`summary.md`](insights/summary.md) — итоговое аналитическое саммари по GA4: состояние продукта, сильные и слабые места, точки роста, ограничения и приоритет действий;
- [`countries_model.md`](insights/countries_model.md) — методику сценарной оценки потенциальной посещаемости по странам, а [`countries_model_calc.xlsx`](insights/countries_model_calc.xlsx) — исходные коэффициенты и формулы расчёта.

Страновая модель вынесена отдельно от воспроизводимых GA4-KPI: она использует собственную базу в 108 000 пользователей, канадский benchmark проникновения `0,0002` и коэффициент похожести рынка `K`.

### 5. Гипотезы и A/B-тесты

[`hypotheses/`](hypotheses/) содержит четыре независимых исследовательских модуля. В каждой папке есть описание гипотезы, самостоятельный notebook, локальные данные, primary/secondary metrics, guardrails, power analysis и критерий принятия решения.

| № | Гипотеза | Primary metric | Материалы |
|---|---|---|---|
| H1 | Локализованный вход в магазин | Session purchase conversion | [`h1_local_storefront/`](hypotheses/h1_local_storefront/) |
| H2 | Delivery-first checkout | Checkout → purchase conversion | [`h2_delivery_first_checkout/`](hypotheses/h2_delivery_first_checkout/) |
| H3 | Скидка high-intent непокупателям | 7-day purchase conversion | [`h3_high_intent_discount/`](hypotheses/h3_high_intent_discount/) |
| H4 | Промокод на второй заказ | 30-day repeat purchase rate | [`h4_repeat_purchase/`](hypotheses/h4_repeat_purchase/) |

## Структура репозитория

```text
.
├── task.md                 # постановка задачи
├── eda/                    # EDA и словарь исходных полей
├── datamart/               # публикационные аналитические витрины
├── analysis/               # продуктовый анализ по направлениям
├── insights/               # аналитическое саммари и страновая сценарная модель
├── hypotheses/             # гипотезы, данные и дизайн A/B-тестов
│   ├── h1_local_storefront/
│   ├── h2_delivery_first_checkout/
│   ├── h3_high_intent_discount/
│   └── h4_repeat_purchase/
├── scripts/                # автоматическая проверка репозитория
└── SUBMISSION_CHECKLIST.md # checklist перед публикацией
```

## Ключевые результаты

| KPI | Значение | Определение |
|---|---:|---|
| Оборот | **$124 839** | Сумма оборота дедуплицированных заказов |
| Заказы | **1 770** | Уникальные `order_key` |
| Средний чек | **$70,53** | Оборот / заказы |
| Уникальные покупатели | **1 532** | Уникальные `user_pseudo_id` с заказом |
| Сквозная user conversion | **1,89%** | 1 484 последовательных purchase-users / 78 383 session-start users |

Дополнительные выводы:

- Во второй половине месяца заказы выросли на 65%, оборот — на 70%.
- Repeat buyers — 9,2% покупателей, но формируют 21,4% заказов и 19,3% оборота.
- Найдено 430 high-intent непокупателей с 3+ сессиями и checkout.
- 34% проданных SKU формируют 80% оборота.
- США, Канада и Индия вместе дают 63,8% оборота.
- Статистически значимого различия buyer rate между основными устройствами не найдено (`p = 0,194`).

### Сценарная модель странового потенциала

Модель в [`insights/`](insights/) оценивает потенциальную посещаемость как `население × benchmark × K`, где `K` учитывает покупательную способность, развитие e-commerce, популярность Google, digital-развитие и логистику. Например, для Индии расчёт даёт около 206 тыс. потенциальных пользователей и сценарный прирост около 1 998% относительно текущей базы модели.

Это инструмент сравнения и приоритизации рынков, а не точный forecast или доказанный uplift. Перед бизнес-использованием необходимо подтвердить источники внешних факторов, согласовать веса `K` и устранить расхождение между базой 108 000 пользователей и значением 108 668 в итоговой формуле книги.

## Задачи продуктовой аналитики

| Задачи | Исследование |
|---|---|
| Структура витрин и логика сборки | [`datamart/mart_catalog.csv`](datamart/mart_catalog.csv), [`eda/`](eda/) |
| Готовые витрины под dashboard и выгрузки | [`datamart/`](datamart/) |
| Основной dashboard состояния продукта | [DataLens](https://datalens.yandex/hc6m2ilh4kwg0), [`06_executive_dashboard.ipynb`](analysis/06_executive_dashboard.ipynb) |
| Ключевые метрики и динамика  | notebooks `00`, `01`, `06` |
| Разрезы по значимым сегментам  | notebooks `01`–`04` |
| Аналитическое саммари  | [`insights/summary.md`](insights/summary.md) |
| Сильные и слабые места продукта  | [`insights/summary.md`](insights/summary.md) |
| Точки роста и ключевые выводы  | [`insights/summary.md`](insights/summary.md) |
| Сценарная оценка потенциала стран | [`insights/countries_model.md`](insights/countries_model.md), [`countries_model_calc.xlsx`](insights/countries_model_calc.xlsx) |
| 3–5 продуктовых гипотез  | [`hypotheses/`](hypotheses/) |
| Проблема, метрика и способ проверки каждой гипотезы  | отдельный README и notebook в каждой hypothesis-папке |
| Презентация для 10-минутной защиты  | [Google Slides](https://docs.google.com/presentation/d/1XsDeeqi29tBQAbX47xA8e3vxXRCt-dn7tpIC2wo-zIc/edit?slide=id.g3f83b944592_3_12&pli=1#slide=id.g3f83b944592_3_12) |

## Воспроизведение

Требуется Python 3.12.

```bash
python -m venv venv
venv/bin/pip install -r analysis/requirements.txt

# При наличии сырого CSV обновить cart-метрики и событийную воронку
venv/bin/python scripts/enrich_cart_metrics.py

# Выполнить продуктовые notebooks
venv/bin/jupyter nbconvert --to notebook --execute --inplace \
  analysis/*.ipynb --ExecutePreprocessor.timeout=240

# Пересоздать и выполнить hypothesis notebooks и локальные datasets
venv/bin/python hypotheses/build_notebooks.py

# Проверить структуру, notebooks, ссылки, витрины и KPI
venv/bin/python scripts/validate_repository.py
```

## Ограничения

- Период анализа ограничен 30 днями; сезонность и долгосрочный retention не измеряются.
- Обфусцированный `user_pseudo_id` не заменяет стабильный customer ID.
- В данных нет явного `route_id`/`cta_id`, полного exposure logging и session-level последовательности для всех сценариев.
- Отсутствуют margin, stock, coupon, payment decline, delivery SLA и надёжные refund/cancel данные.
- `traffic_source__*` описывает first-touch acquisition, а не источник текущей сессии.
- Страновая модель рассчитывается в опубликованной книге, но внешние значения населения и факторов `K` не имеют source table с датами и URL; кроме того, подписи весов и фактическая формула `K` расходятся.

Наблюдательные результаты используются для выбора направлений экспериментов и не интерпретируются как доказанные причинные эффекты.
