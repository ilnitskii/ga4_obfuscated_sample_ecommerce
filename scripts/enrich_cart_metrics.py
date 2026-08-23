"""Add reproducible add_to_cart event counts to publication CSV marts."""

from __future__ import annotations

from pathlib import Path

import duckdb
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/ga4_november_2020.csv"
MART = ROOT / "datamart"

if not RAW.is_file():
    raise SystemExit(f"Raw GA4 CSV not found: {RAW}")

con = duckdb.connect()
con.execute("PRAGMA threads=4")
con.execute("SET temp_directory='/tmp/ga4_cart_enrichment'")
con.execute(
    f"""
    CREATE TEMP TABLE cart_events AS
    SELECT
        user_pseudo_id::VARCHAR AS user_pseudo_id,
        strptime(event_date::VARCHAR, '%Y%m%d')::DATE AS date,
        coalesce(nullif(traffic_source__source, ''), '<Other>') AS acquisition_source,
        coalesce(nullif(traffic_source__medium, ''), '<Other>') AS acquisition_medium,
        coalesce(nullif(device__category, ''), '<Other>') AS device_category
    FROM read_csv_auto(
        '{RAW.as_posix()}',
        header=true,
        sample_size=200000,
        types={{'user_pseudo_id': 'VARCHAR'}}
    )
    WHERE event_name = 'add_to_cart'
    """
)


def merge_count(path: Path, keys: list[str], counts: pd.DataFrame) -> None:
    dtype = {"user_pseudo_id": "string"} if "user_pseudo_id" in keys else None
    frame = pd.read_csv(path, dtype=dtype, low_memory=False)
    if "add_to_cart_events" in frame:
        frame = frame.drop(columns="add_to_cart_events")
    frame = frame.merge(counts, on=keys, how="left")
    frame["add_to_cart_events"] = frame["add_to_cart_events"].fillna(0).astype(int)
    frame.to_csv(path, index=False)


user_counts = con.execute(
    """
    SELECT user_pseudo_id, count(*)::BIGINT AS add_to_cart_events
    FROM cart_events
    GROUP BY 1
    """
).df()
user_counts["user_pseudo_id"] = user_counts["user_pseudo_id"].astype("string")
merge_count(MART / "mart_user_segments.csv", ["user_pseudo_id"], user_counts)

daily_counts = con.execute(
    """
    SELECT date, count(*)::BIGINT AS add_to_cart_events
    FROM cart_events
    GROUP BY 1
    """
).df()
daily_counts["date"] = daily_counts["date"].astype(str)
daily = pd.read_csv(MART / "mart_daily_kpis.csv", low_memory=False)
daily["date"] = pd.to_datetime(daily["date"]).dt.date.astype(str)
if "add_to_cart_events" in daily:
    daily = daily.drop(columns="add_to_cart_events")
daily = daily.merge(daily_counts, on="date", how="left")
daily["add_to_cart_events"] = daily["add_to_cart_events"].fillna(0).astype(int)
daily.to_csv(MART / "mart_daily_kpis.csv", index=False)

channel_counts = con.execute(
    """
    SELECT
        acquisition_source,
        acquisition_medium,
        device_category,
        count(*)::BIGINT AS add_to_cart_events
    FROM cart_events
    GROUP BY 1, 2, 3
    """
).df()
merge_count(
    MART / "mart_channel_device.csv",
    ["acquisition_source", "acquisition_medium", "device_category"],
    channel_counts,
)

funnel_events = con.execute(
    f"""
    WITH selected AS (
        SELECT
            event_name,
            user_pseudo_id::VARCHAR AS user_pseudo_id,
            (SELECT json_extract_string(p.value, '$.value.int_value')
               FROM json_each(r.event_params) p
              WHERE json_extract_string(p.value, '$.key') = 'ga_session_id'
              LIMIT 1) AS ga_session_id
        FROM read_csv_auto(
            '{RAW.as_posix()}',
            header=true,
            sample_size=200000,
            types={{'user_pseudo_id': 'VARCHAR'}}
        ) r
        WHERE event_name IN ('session_start', 'view_item', 'add_to_cart', 'begin_checkout', 'purchase')
    )
    SELECT
        event_name,
        count(*)::BIGINT AS event_count,
        count(DISTINCT user_pseudo_id)::BIGINT AS users_context,
        count(DISTINCT user_pseudo_id || ':' || ga_session_id)::BIGINT AS sessions_context
    FROM selected
    GROUP BY 1
    """
).df()
order = {"session_start": 1, "view_item": 2, "add_to_cart": 3, "begin_checkout": 4, "purchase": 5}
funnel_events["step_order"] = funnel_events["event_name"].map(order)
funnel_events = funnel_events.sort_values("step_order")
funnel_events["conversion_from_previous_pct"] = (
    100 * funnel_events["event_count"] / funnel_events["event_count"].shift()
).fillna(100)
view_count = int(funnel_events.loc[funnel_events["event_name"].eq("view_item"), "event_count"].iloc[0])
funnel_events["conversion_from_view_pct"] = 100 * funnel_events["event_count"] / view_count
funnel_events[
    [
        "step_order",
        "event_name",
        "event_count",
        "users_context",
        "sessions_context",
        "conversion_from_previous_pct",
        "conversion_from_view_pct",
    ]
].to_csv(MART / "mart_funnel_events.csv", index=False)

print(
    f"Added add_to_cart_events from {len(user_counts):,} cart users "
    "and rebuilt mart_funnel_events.csv"
)
