# Описание столбцов `ga4_obfuscated_sample_ecommerce`

В исходной схеме BigQuery вложенные поля записываются через точку, например
`device.category` и `ecommerce.transaction_id`. В DataFrame они распрямлены с
разделителем `__`: `device__category`, `ecommerce__transaction_id` и т. д.

## Событие и пользователь

| Столбец в DataFrame | Тип в BigQuery | Описание |
|---|---|---|
| `event_date` | `STRING` | Дата регистрации события в формате `YYYYMMDD`, в часовом поясе ресурса GA4. Это не timestamp. |
| `event_timestamp` | `INTEGER` | Время получения события Google Analytics: Unix timestamp в микросекундах, UTC. Несколько событий из одного запроса могут иметь одинаковое значение. Преобразование в pandas: `pd.to_datetime(df['event_timestamp'], unit='us', utc=True)`. |
| `event_name` | `STRING` | Название события, например `page_view`, `view_item`, `add_to_cart` или `purchase`. |
| `event_params` | `ARRAY<STRUCT>` | Повторяющийся массив параметров события. Каждый элемент содержит `key` и `value`, где значение находится в одном из полей `string_value`, `int_value`, `double_value` или `float_value`. Здесь обычно находятся `ga_session_id`, `page_location`, `page_title`, `engagement_time_msec` и другие параметры. |
| `event_bundle_sequence_id` | `INTEGER` | Последовательный номер пакета событий, в составе которого событие было загружено в GA4. Это не уникальный идентификатор события. |
| `user_pseudo_id` | `STRING` | Псевдонимный идентификатор пользователя или браузера, назначаемый при первом посещении сайта. Для Web обычно связан с клиентским идентификатором браузера. Один человек на разных устройствах может иметь разные значения. |
| `privacy_info__uses_transient_token` | `STRING` | Показывает, применялся ли временный токен для измерения без cookies, когда пользователь запретил Analytics Storage. Возможные значения: `Yes`, `No`, `Unset`; в старых данных часто `NULL`. |
| `user_properties` | `ARRAY<STRUCT>` | Массив пользовательских свойств. Элемент содержит имя свойства `key`, его типизированное значение и `set_timestamp_micros` — время последней установки свойства. |
| `user_first_touch_timestamp` | `INTEGER` | Unix timestamp в микросекундах первого посещения сайта или первого открытия приложения данным пользователем. |
| `user_ltv__revenue` | `FLOAT` | Накопленный Lifetime Value пользователя — связанная с ним суммарная выручка. |
| `user_ltv__currency` | `STRING` | Код валюты, в которой выражен `user_ltv__revenue`, обычно код ISO 4217, например `USD`. |

## Устройство

| Столбец в DataFrame | Тип в BigQuery | Описание |
|---|---|---|
| `device__category` | `STRING` | Категория устройства: `desktop`, `mobile` или `tablet`. |
| `device__mobile_brand_name` | `STRING` | Производитель или бренд устройства, например Apple, Samsung или Google. |
| `device__mobile_model_name` | `STRING` | Техническое название модели устройства. |
| `device__mobile_marketing_name` | `STRING` | Коммерческое, маркетинговое название модели устройства. |
| `device__operating_system` | `STRING` | Операционная система, например Windows, Macintosh, Android или iOS. |
| `device__operating_system_version` | `STRING` | Версия операционной системы. |
| `device__language` | `STRING` | Язык операционной системы или устройства. |
| `device__is_limited_ad_tracking` | `BOOLEAN` | Состояние настройки ограничения рекламного отслеживания на устройстве. Для веб-данных часто отсутствует. |
| `device__web_info__browser` | `STRING` | Браузер, в котором пользователь просматривал сайт, например Chrome или Safari. |
| `device__web_info__browser_version` | `STRING` | Версия браузера. |

## География

Географические значения определяются преимущественно по IP-адресу на момент
события, а не по адресу пользователя.

| Столбец в DataFrame | Тип в BigQuery | Описание |
|---|---|---|
| `geo__continent` | `STRING` | Континент, откуда было зарегистрировано событие. |
| `geo__sub_continent` | `STRING` | Субконтинент или географический субрегион, например Northern America или Western Europe. |
| `geo__country` | `STRING` | Страна события. |
| `geo__region` | `STRING` | Административный регион: область, штат, провинция и т. п. |
| `geo__city` | `STRING` | Город события. |
| `geo__metro` | `STRING` | Метрополитенский регион, если он может быть определён. Особенно применимо к рынку США. |

## Источник привлечения

`traffic_source__*` описывает источник, который **впервые привлёк пользователя**,
а не источник текущего события или текущей сессии. Эти значения обычно не
меняются при последующих визитах.

| Столбец в DataFrame | Тип в BigQuery | Описание |
|---|---|---|
| `traffic_source__medium` | `STRING` | Канал или medium первого привлечения, например `organic`, `cpc`, `referral`, `email` или `(none)`. |
| `traffic_source__name` | `STRING` | Название кампании, впервые привлёкшей пользователя. |
| `traffic_source__source` | `STRING` | Источник первого привлечения, например `google`, домен-реферер или `(direct)`. |
| `stream_id` | `STRING` | Числовой идентификатор потока данных GA4, представленный строкой. |
| `platform` | `STRING` | Платформа потока: `WEB`, `IOS` или `ANDROID`. В данном ecommerce web sample обычно `WEB`. |

## Товары и ecommerce

| Столбец в DataFrame | Тип в BigQuery | Описание |
|---|---|---|
| `items` | `ARRAY<STRUCT>` | Массив товаров, которые находятся в корзине у пользователя на момент события. Один элемент обычно содержит `item_id`, `item_name`, `item_brand`, категории, вариант, цену, количество, товарную выручку, купон, список и параметры промоакции. |
| `ecommerce__transaction_id` | `STRING` | Идентификатор ecommerce-транзакции. Используется, в частности, для покупки или возврата и дедупликации транзакций. |
| `event_value_in_usd` | `FLOAT` | Значение параметра события `value`, пересчитанное GA4 в доллары США. Не обязательно равно ecommerce-выручке: это зависит от значения, переданного в параметре `value`. |
| `ecommerce__total_item_quantity` | `INTEGER` | Общее количество товарных единиц в событии: сумма `items.quantity`. Например, две единицы одного товара и три другого дают значение `5`. |
| `ecommerce__purchase_revenue_in_usd` | `FLOAT` | Выручка события покупки, пересчитанная в USD. Заполняется для `purchase`. |
| `ecommerce__purchase_revenue` | `FLOAT` | Выручка события покупки в исходной или локальной валюте события. Заполняется для `purchase`. |
| `ecommerce__tax_value_in_usd` | `FLOAT` | Сумма налога в событии, пересчитанная в USD. |
| `ecommerce__tax_value` | `FLOAT` | Сумма налога в локальной валюте события. |
| `ecommerce__unique_items` | `INTEGER` | Количество уникальных товарных позиций. Уникальность определяется по комбинации `item_id`, `item_name` и `item_brand`, а не по `quantity`. |

## Особенности sample-датасета

`ga4_obfuscated_sample_ecommerce` содержит данные Google Merchandise Store за
период с 1 ноября 2020 года по 31 января 2021 года. В результате обфускации
значения могут быть заменены на `<Other>`, `NULL` или пустую строку, а логическая
согласованность между отдельными полями иногда нарушена. Поэтому `NULL` здесь не
всегда означает реальное отсутствие признака.

## Источники

- [Официальная схема GA4 BigQuery Export](https://support.google.com/analytics/answer/7029846)
- [Описание публичного `ga4_obfuscated_sample_ecommerce`](https://developers.google.com/analytics/bigquery/web-ecommerce-demo-dataset)
