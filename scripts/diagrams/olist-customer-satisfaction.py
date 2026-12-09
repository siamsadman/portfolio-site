"""Data model diagram for /projects/olist-customer-satisfaction. Facts: github.com/siamsadman/
olist-customer-satisfaction-dashboard README, sql/01_schema.sql and the Power BI model view.
Run from the repo root: py scripts/diagrams/olist-customer-satisfaction.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import render
from _olist_common import strip

def model(g):
    g.title("Customer Experience & Satisfaction: the data model",
            "Olist part 3 of 3. A bridge-heavy dimensional model, not a textbook star: each departure from the star has a reason.")
    strip(g, "dimensional model")
    g.box(30, 172, 1170, 600, "POWER BI MODEL · SHARED DIMENSIONS FROM PARTS 1 AND 2, UNMODIFIED")
    g.card(440, 330, 260, 110, "fact_reviews", ["one row per review, 98,410", "score, comment, creation and", "answer dates, response time"], hl=True)
    # left: customer via bridge_review_order, dates
    g.card(60, 196, 240, 70, "dim_customer", ["shared"])
    g.card(60, 300, 240, 120, "bridge_review_order", ["review ↔ order, 99,224 rows", "carries delivery and order", "value for the drivers page"])
    g.rel([(180, 268), (180, 296)]); g.label(188, 274, "both")
    g.rel([(302, 360), (436, 360)]); g.label(314, 344, "both directions")
    g.card(60, 470, 240, 104, "dim_date", ["4 relationships, 1 active:", "review creation (solid)", "others dashed"], step=18)
    g.rel([(140, 422), (140, 466)], dashed=True); g.rel([(220, 422), (220, 466)], dashed=True)
    g.label(228, 436, "delivered, estimated")
    g.rel([(302, 500), (470, 500), (470, 442)])
    g.rel([(302, 540), (510, 540), (510, 442)], dashed=True)
    g.label(316, 506, "creation"); g.label(316, 546, "answer")
    # right: product and seller bridges
    g.card(760, 196, 200, 84, "bridge_review_product", ["review ↔ product", "102,172 rows"])
    g.card(990, 196, 170, 84, "dim_product", ["shared"])
    g.rel([(962, 238), (986, 238)])
    g.card(760, 470, 200, 84, "bridge_review_seller", ["review ↔ seller", "99,549 rows"])
    g.card(990, 470, 170, 84, "dim_seller", ["shared"])
    g.rel([(962, 512), (986, 512)])
    g.rel([(702, 360), (730, 360), (730, 238), (756, 238)])
    g.rel([(702, 410), (730, 410), (730, 512), (756, 512)])
    g.label(738, 290, "both"); g.label(738, 448, "both")
    g.card(760, 320, 400, 120, "bridge_review_category_delay", ["103,831 rows, pre-flattened in SQL", "no relationships: the category by delivery", "heatmap reads it directly"], dashed=True)
    g.note(620, "789 review IDs appear against more than one order, so reviews reach orders, sellers and products through bridges, two hops from the dimensions.")
    g.note(640, "Three DAX attempts at the category by delay heatmap gave wrong but plausible numbers, so that join moved to SQL in a disconnected table.")

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    render("olist-customer-satisfaction", "data-model", model, H=680, root=root)
