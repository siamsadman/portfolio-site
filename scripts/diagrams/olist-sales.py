"""Data model diagram for /projects/olist-sales. Facts: github.com/siamsadman/olist-sales-dashboard
README, sql/01_schema.sql and the Power BI model view. Run from the repo root: py scripts/diagrams/olist-sales.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import render
from _olist_common import strip

def model(g):
    g.title("Sales & Revenue Performance: the data model",
            "Olist part 1 of 3. Two fact tables at different grains, joined through dim_order so neither multiplies the other.")
    strip(g)
    g.box(30, 172, 1170, 560, "POWER BI MODEL · ALL RELATIONSHIPS ONE TO MANY, SINGLE DIRECTION")
    dims = [(210, "dim_date", ["one row per day", "date_key yyyymmdd"]),
            (320, "dim_customer", ["key customer_unique_id", "one row per person"]),
            (430, "dim_product", ["one row per product", "category names"])]
    for y, t, l in dims:
        g.card(60, y, 210, 84, t, l)
        g.rel([(272, y + 42), (380, y + 42), (380, 372), (476, 372)])
    g.label(392, 356, "1 : many")
    g.card(480, 320, 240, 110, "fact_order_items", ["one row per order line:", "product, seller, price,", "freight"], hl=True)
    g.card(500, 470, 200, 74, "dim_seller", ["one row per seller"])
    g.rel([(600, 468), (600, 432)])
    g.card(780, 196, 200, 84, "dim_order", ["one row per order", "status, order date"])
    g.rel([(820, 282), (820, 372), (722, 372)])
    g.rel([(940, 282), (940, 318)])
    g.label(828, 300, "1 : many")
    g.card(860, 320, 240, 110, "fact_payments", ["one row per payment", "record: type, value,", "installments"], hl=True)
    g.card(860, 460, 240, 84, "_Measures", ["DAX measures only,", "no relationships"], dashed=True)
    g.note(580, "Both facts share order_id, but it is unique in neither, so a direct link would be many to many and silently inflate revenue and payment totals.")
    g.note(600, "dim_order sits between them as a real dimension, so each fact relates to it many to one.")

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    render("olist-sales", "data-model", model, H=640, root=root)
