"""Diagram for /projects/olist-dbt-databricks. Facts: github.com/siamsadman/olist-dbt-databricks README,
dbt_project.yml and databricks.yml. Run from the repo root: py scripts/diagrams/olist-dbt-databricks.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import render

def pipeline(g):
    g.title("Olist on Databricks: the three dashboards' pipelines rebuilt in dbt",
            "Databricks Free Edition, Unity Catalog, serverless SQL warehouse. Data: Olist Brazilian E-Commerce (Kaggle).")
    y, h = 140, 132
    g.card(30, y, 150, h, "Olist CSVs", ["9 files", "uploaded to the", "volume", "olist_raw.landing"])
    g.flow([(182, y + 66), (204, y + 66)])
    g.card(208, y, 162, h, "Raw tables", ["olist_raw", "9 tables,", "every column text"])
    g.flow([(372, y + 66), (412, y + 66)])
    g.box(396, 104, 1000, 420, "dbt · 25 MODELS · 57 TESTS · 1 SEED")
    g.card(416, y, 168, h, "Staging", ["9 views", "cast, rename,", "fix source typos"])
    g.card(612, 232, 168, 96, "Intermediate", ["1 view: int_orders__", "delivery_status"])
    g.card(806, y, 176, h, "Marts", ["15 tables", "Part 1: sales", "Part 2: logistics", "Part 3: reviews"], hl=True)
    g.flow([(586, y + 40), (802, y + 40)])
    g.flow([(586, y + 100), (600, y + 100), (600, 280), (608, 280)])
    g.flow([(782, 280), (794, 280), (794, y + 110), (802, y + 110)])
    g.card(612, 342, 190, 66, "Seed", ["category_name_overrides"])
    g.flow([(804, 376), (890, 376), (890, y + h + 4)])
    g.flow([(1002, y + 66), (1030, y + 66)])
    g.card(1034, y, 136, h, "Dashboard", ["Databricks", "AI/BI"], hl=True)
    g.card(1034, 300, 136, 110, "dbt Docs", ["static site", "on Vercel"])
    # orchestration and add-ons
    g.card(30, 300, 340, 110, "Databricks Asset Bundle", ["serverless job olist_dbt_build runs `dbt build`", "first run: 83 of 83 passed (25 models,", "57 tests, 1 seed)"])
    g.flow([(372, 355), (412, 355)], dashed=True)
    g.label(376, 340, "runs")
    g.box(30, 440, 1170, 560, "ADD-ON A · LAKEFLOW DECLARATIVE PIPELINE · SEPARATE SCHEMA olist_lakeflow")
    g.card(46, 470, 250, 74, "Volume olist_lakeflow.landing", ["orders split into 2 batch files"])
    g.flow([(298, 507), (326, 507)])
    g.card(330, 470, 380, 74, "bronze_orders (Auto Loader)", ["3 expectations: warn, drop, fail on violation"])
    g.flow([(712, 507), (740, 507)])
    g.card(744, 470, 410, 74, "orders_per_month", ["materialized view: 25 months, 99,441 orders"])
    g.note(584, "Add-on B: a Unity Catalog row filter on dim_customer (admins see all, others see SP), re-attached by dbt hooks on every build. Tested with a simulated non-member only.")

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    render("olist-dbt-databricks", "pipeline", pipeline, H=620, root=root)
