"""Data model diagram for /projects/olist-logistics. Facts: github.com/siamsadman/olist-logistics-dashboard
README, sql/01_schema.sql and the Power BI model view. Run from the repo root: py scripts/diagrams/olist-logistics.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import render
from _olist_common import strip

def model(g):
    g.title("Logistics & Delivery Performance: the data model",
            "Olist part 2 of 3. A new order-grain fact table, reusing part 1's dimensions without changing any existing row.")
    strip(g)
    g.box(30, 172, 1170, 580, "POWER BI MODEL")
    # centre fact
    g.card(470, 300, 260, 136, "fact_deliveries", ["one row per order, 99,441", "five date keys, freight,", "delay and timing columns", "built new, part 1 untouched"], hl=True)
    # customer
    g.card(60, 204, 220, 76, "dim_customer", ["shared with part 1"])
    g.rel([(282, 242), (420, 242), (420, 330), (466, 330)])
    # bridges + dims, left bottom and top right
    g.card(60, 330, 220, 84, "bridge_order_seller", ["order_id + seller_id", "orders with 2+ sellers"])
    g.rel([(282, 372), (466, 372)]); g.label(300, 356, "both directions")
    g.card(60, 460, 220, 76, "dim_seller", ["shared with part 1"])
    g.rel([(170, 458), (170, 416)])
    g.card(470, 196, 260, 76, "bridge_order_product", ["order_id + product_id"])
    g.rel([(600, 274), (600, 296)]); g.label(608, 278, "both directions")
    g.card(800, 196, 220, 76, "dim_product", ["shared with part 1"])
    g.rel([(798, 234), (732, 234)])
    # dates
    g.card(860, 330, 300, 150, "dim_date", ["shared; extended by 26 rows", "for estimated delivery dates", "", "5 relationships, 1 active:", "purchase (solid), the other 4 by", "USERELATIONSHIP (dashed)"], step=17)
    g.rel([(732, 330), (856, 330)])
    for i, y in enumerate([350, 370, 390, 410]):
        g.rel([(732, y), (856, y)], dashed=True)
    g.note(600, "Bridge tables, not a single seller or category per order: about 1.3% of orders genuinely span more than one seller.")
    g.note(620, "Relationships run one to many from each dimension; the two fact-to-bridge links filter in both directions, as in the model view.")

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    render("olist-logistics", "data-model", model, H=660, root=root)
