# H3. Скидка high-intent непокупателям

## Проблема

Часть пользователей возвращается несколько раз и доходит до checkout, но не совершает покупку. В ноябрьской витрине найдено 430 пользователей с 3+ сессиями, checkout и нулём заказов.

## Гипотеза

Если при следующем визите дать eligible user персональную скидку 10% на 48 часов, то 7-day purchase conversion вырастет.

## A/B-дизайн

| Элемент | Определение |
|---|---|
| Рандомизация | User-level 50/50, закрепление варианта |
| Контроль | Текущий сайт |
| Тест | Персональный промокод 10% на 48 часов |
| Primary metric | `eligible users with order in 7 days / assigned eligible users` |
| Secondary | Revenue per eligible user, AOV, time to purchase |
| Guardrails | Gross margin per eligible user, refunds, unsubscribe |
| Критерий | Значимый рост CR7d без снижения gross margin per eligible user |

## Данные и ограничения

- `data/eligible_users.csv` — 430 eligible users и их агрегированные признаки.
- `data/segment_summary.csv` — шаги формирования аудитории.
- `data/power_scenarios.csv` — MDE и требуемая выборка.
- `h3_high_intent_discount_ab_test.ipynb` — полный анализ сегмента и power analysis.

Сценарий 5,0% → 6,5% требует около 3 780 users/arm. При текущем потоке сначала нужны A/A-тест, проверка трекинга и накопление аудитории.
