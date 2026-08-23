# Checklist перед публикацией

- [ ] README открывается без битых относительных ссылок.
- [ ] Ссылки на Google Slides и DataLens доступны без запроса прав.
- [ ] На DataLens выбран период 01.11.2020–30.11.2020 и сброшены дополнительные фильтры.
- [ ] KPI совпадают: $124 839, 1 770 заказов, AOV $70,53, 1 532 покупателя, сквозная конверсия 1,89%.
- [ ] В `datamart/` опубликованы все CSV из `mart_catalog.csv`.
- [ ] В notebooks нет error-outputs и абсолютных локальных путей.
- [ ] Сырые данные, `venv`, QA-скриншоты, временные PPTX/HTML и кэши не попадают в Git.
- [ ] Четыре гипотезы называются и нумеруются одинаково в README, `hypotheses/` и презентации.
- [ ] В каждой hypothesis-папке есть README, выполненный notebook и локальные CSV в `data/`.
- [ ] Внешние country benchmarks не выдаются за воспроизводимые GA4-метрики.
- [ ] `venv/bin/python scripts/validate_repository.py` завершается сообщением `Repository validation: OK`.
