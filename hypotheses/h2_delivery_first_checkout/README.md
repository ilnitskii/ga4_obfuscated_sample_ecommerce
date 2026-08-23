# H2. Delivery-first checkout

## Проблема

Срок, стоимость доставки, наличие трекинга и условия возврата могут становиться известны слишком поздно. GA4 показывает отвал между checkout и purchase, но не раскрывает его причину.

## Гипотеза

Если показать delivery promise до оплаты, то последовательная checkout → purchase conversion вырастет.

## A/B-дизайн

| Элемент | Определение |
|---|---|
| Рандомизация | Пользователь или checkout ID |
| Контроль | Текущий checkout |
| Тест | ETA, стоимость, трекинг и возврат до оплаты |
| Primary metric | `eligible checkout sessions with later purchase / checkout sessions` |
| Secondary | Payment start rate, revenue per checkout, время до покупки |
| Guardrails | Margin, payment errors, отмены, возвраты, SLA доставки |
| Критерий | Рост primary metric без ухудшения margin и операционных метрик |

## Данные и ограничения

- `data/funnel_baseline.csv` — последовательная user-level воронка.
- `data/checkout_by_channel_device.csv` — event-count proxy по каналам и устройствам.
- `data/power_scenarios.csv` — сценарная оценка размера выборки.
- `h2_delivery_first_checkout_ab_test.ipynb` — baseline и дизайн теста.

Текущий показатель 36,11% — месячный user-level proxy, а не session-level causal baseline. Для теста нужны `checkout_id`, delivery impression, shipping option, payment status, refund и фактический SLA.
