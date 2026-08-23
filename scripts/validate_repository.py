"""Validate the publication structure and the DataLens KPI contract."""

from __future__ import annotations

import json
import math
import re
from pathlib import Path
from urllib.parse import unquote

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "README.md",
    "task.md",
    "eda/README.md",
    "eda/columns.md",
    "analysis/README.md",
    "insights/summary.md",
    "insights/countries_model.md",
    "insights/countries_model_calc.xlsx",
    "hypotheses/README.md",
    "hypotheses/build_notebooks.py",
    "scripts/enrich_cart_metrics.py",
    "datamart/mart_catalog.csv",
    "datamart/mart_transactions.csv",
    "datamart/mart_user_funnel.csv",
]

EXPECTED_NOTEBOOKS = [
    "eda/01_eda.ipynb",
    "analysis/00_product_health.ipynb",
    "analysis/01_funnel_channels_devices.ipynb",
    "analysis/02_user_segments_retention.ipynb",
    "analysis/03_products_assortment.ipynb",
    "analysis/04_geography_markets.ipynb",
    "analysis/05_recommendations_ab_tests.ipynb",
    "analysis/06_executive_dashboard.ipynb",
    "hypotheses/h1_local_storefront/h1_local_storefront_ab_test.ipynb",
    "hypotheses/h2_delivery_first_checkout/h2_delivery_first_checkout_ab_test.ipynb",
    "hypotheses/h3_high_intent_discount/h3_high_intent_discount_ab_test.ipynb",
    "hypotheses/h4_repeat_purchase/h4_repeat_purchase_ab_test.ipynb",
]

HYPOTHESIS_DATA = [
    "hypotheses/h1_local_storefront/data/country_baseline.csv",
    "hypotheses/h1_local_storefront/data/power_scenarios.csv",
    "hypotheses/h2_delivery_first_checkout/data/funnel_baseline.csv",
    "hypotheses/h2_delivery_first_checkout/data/checkout_by_channel_device.csv",
    "hypotheses/h2_delivery_first_checkout/data/power_scenarios.csv",
    "hypotheses/h3_high_intent_discount/data/eligible_users.csv",
    "hypotheses/h3_high_intent_discount/data/segment_summary.csv",
    "hypotheses/h3_high_intent_discount/data/power_scenarios.csv",
    "hypotheses/h4_repeat_purchase/data/repeat_buyers.csv",
    "hypotheses/h4_repeat_purchase/data/repeat_summary.csv",
    "hypotheses/h4_repeat_purchase/data/power_scenarios.csv",
]


def fail(message: str) -> None:
    raise SystemExit(f"Repository validation: FAILED — {message}")


for relative in REQUIRED:
    if not (ROOT / relative).is_file():
        fail(f"missing {relative}")

for relative in HYPOTHESIS_DATA:
    if not (ROOT / relative).is_file():
        fail(f"missing {relative}")

markdown_paths = [ROOT / "README.md", *ROOT.glob("*/README.md"), *ROOT.glob("hypotheses/*/README.md")]
for markdown_path in markdown_paths:
    markdown = markdown_path.read_text(encoding="utf-8")
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", markdown):
        if target.startswith(("http://", "https://", "#")):
            continue
        relative_target = unquote(target.split("#", 1)[0])
        resolved = (markdown_path.parent / relative_target).resolve()
        if not resolved.exists():
            fail(f"broken link in {markdown_path.relative_to(ROOT)}: {target}")

for name in EXPECTED_NOTEBOOKS:
    path = ROOT / name
    if not path.is_file():
        fail(f"missing {name}")
    notebook = json.loads(path.read_text(encoding="utf-8"))
    serialized = json.dumps(notebook, ensure_ascii=False)
    if "/Users/" in serialized or "file://" in serialized:
        fail(f"{name} contains an absolute local path")
    errors = [
        output
        for cell in notebook.get("cells", [])
        for output in cell.get("outputs", [])
        if output.get("output_type") == "error"
    ]
    if errors:
        fail(f"{name} contains {len(errors)} error output(s)")

transactions = pd.read_csv(ROOT / "datamart" / "mart_transactions.csv")
orders = len(transactions)
revenue = float(transactions["revenue_usd"].sum())
aov = revenue / orders
buyers = int(transactions["user_pseudo_id"].nunique())

expected = {"orders": 1770, "revenue": 124839.0, "aov": 70.53, "buyers": 1532}
actual = {"orders": orders, "revenue": revenue, "aov": aov, "buyers": buyers}
for key, target in expected.items():
    if not math.isclose(actual[key], target, rel_tol=0, abs_tol=0.01):
        fail(f"{key}={actual[key]!r}, expected {target!r}")

funnel = pd.read_csv(ROOT / "datamart" / "mart_user_funnel.csv")
start = int(funnel.loc[funnel["event_name"] == "session_start", "user_count"].iloc[0])
purchase = int(funnel.loc[funnel["event_name"] == "purchase", "user_count"].iloc[0])
conversion = purchase / start * 100
if start != 78383 or purchase != 1484 or not math.isclose(conversion, 1.89, abs_tol=0.01):
    fail(
        "funnel KPI differs from DataLens contract: "
        f"purchase={purchase}, session_start={start}, conversion={conversion:.2f}%"
    )

catalog = pd.read_csv(ROOT / "datamart" / "mart_catalog.csv")
catalog_marts = set(catalog["mart"])
published_marts = {path.stem for path in (ROOT / "datamart").glob("mart_*.csv")}
published_marts.discard("mart_catalog")
if catalog_marts != published_marts:
    fail(
        "mart catalog mismatch: "
        f"missing={sorted(catalog_marts - published_marts)}, "
        f"undocumented={sorted(published_marts - catalog_marts)}"
    )

eligible = pd.read_csv(ROOT / "hypotheses/h3_high_intent_discount/data/eligible_users.csv")
if len(eligible) != 430:
    fail(f"H3 eligible audience={len(eligible)}, expected 430")

repeat = pd.read_csv(ROOT / "hypotheses/h4_repeat_purchase/data/repeat_buyers.csv")
if len(repeat) != 141:
    fail(f"H4 repeat buyers={len(repeat)}, expected 141")

print(
    "Repository validation: OK — "
    f"orders={orders}, revenue=${revenue:,.0f}, AOV=${aov:.2f}, "
    f"buyers={buyers}, funnel={conversion:.2f}%"
)
