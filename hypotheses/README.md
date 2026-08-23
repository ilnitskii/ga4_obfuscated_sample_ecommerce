# Продуктовые гипотезы и A/B-тесты

Каждая гипотеза живёт в отдельной папке и содержит:

- `README.md` — проблема, изменение, метрики, дизайн теста, критерий решения и ограничения;
- самостоятельный `.ipynb` с воспроизводимым baseline и power analysis;
- `data/` с компактными данными, относящимися только к этой гипотезе.

| № | Гипотеза | Primary metric | Папка |
|---|---|---|---|
| H1 | Локализованный вход в магазин | Session purchase conversion | `h1_local_storefront/` |
| H2 | Delivery-first checkout | Checkout → purchase conversion | `h2_delivery_first_checkout/` |
| H3 | Скидка high-intent непокупателям | 7-day purchase conversion | `h3_high_intent_discount/` |
| H4 | Промокод на второй заказ | 30-day repeat purchase rate | `h4_repeat_purchase/` |

H1 и H2 требуют нового exposure/operational tracking. H3 и H4 опираются на измеренные сегменты, но наблюдаемые данные подтверждают только размер и ценность аудитории — не причинный эффект механики.

Пересоздание и выполнение всех hypothesis notebooks:

```bash
venv/bin/python hypotheses/build_notebooks.py
```
