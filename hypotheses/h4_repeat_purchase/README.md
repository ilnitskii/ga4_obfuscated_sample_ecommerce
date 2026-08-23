# H4. Промокод на второй заказ

## Проблема

Repeat buyers составляют 9,2% покупателей, но создают 21,4% заказов и 19,3% оборота. Удержание выглядит перспективным, но месячный период не даёт корректный 30-day cohort baseline.

## Гипотеза

Если после первой покупки дать новому покупателю промокод 10% на второй заказ сроком на 30 дней, то 30-day repeat purchase rate вырастет.

## A/B-дизайн

| Элемент | Определение |
|---|---|
| Рандомизация | Stable customer ID после первого заказа |
| Контроль | Обычная post-purchase коммуникация |
| Тест | Персональный промокод 10% на второй заказ |
| Primary metric | `buyers with second order in 30 days / new buyers with full window` |
| Secondary | Revenue per new buyer, second-order AOV, redemption |
| Guardrails | Contribution margin, refunds, unsubscribe, coupon leakage |
| Критерий | Рост repeat rate без снижения contribution margin per new buyer |

## Данные и ограничения

- `data/repeat_buyers.csv` — агрегированные признаки repeat-сегмента.
- `data/repeat_summary.csv` — сравнение one-time и repeat buyers.
- `data/power_scenarios.csv` — MDE и требуемая выборка.
- `h4_repeat_purchase_ab_test.ipynb` — полный анализ сегмента и power analysis.

Сценарий 9,2% → 11,2% требует около 3 594 новых покупателей на вариант. Для запуска нужен стабильный customer ID, история до эксперимента и полный 30-дневный outcome window.
