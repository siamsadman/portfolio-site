"""Diagrams for /projects/bts-fabric-pipeline. Facts: github.com/siamsadman/bts-fabric-pipeline README
and the project page. Run from the repo root: py scripts/diagrams/bts-fabric-pipeline.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import render

def architecture(g):
    g.title("BTS Airline On-Time Performance: a medallion lakehouse in Microsoft Fabric",
            "US Bureau of Transportation Statistics, January 2020 to June 2026: 78 monthly files, 41.8 million flight records.")
    # sources
    g.box(30, 104, 196, 440, "SOURCE")
    g.card(44, 136, 138, 132, "TranStats", ["monthly zip", "one row per", "flight leg"])
    g.card(44, 288, 138, 132, "BTS lookups", ["carrier tables:", "L_UNIQUE_", "CARRIERS,", "L_AIRLINE_ID"])
    # lakehouse
    g.box(222, 104, 838, 440, "ONELAKE · lh_bts · ONE LAKEHOUSE, LAYERS BY TABLE PREFIX")
    xs = [238, 388, 538, 688]; w = 136; y = 136; h = 132
    g.card(xs[0], y, w, h, "Landing", ["Files/landing", "raw CSV, fetched", "server-side"])
    g.card(xs[1], y, w, h, "Bronze", ["bronze_flights", "explicit schema", "+ audit columns"])
    g.card(xs[2], y, w, h, "Silver", ["silver_flights", "109 → 56 fields", "MERGE on key"])
    g.card(xs[3], y, w, h, "Gold", ["star schema", "2 facts, 5 dims", "natural keys"], hl=True)
    g.flow([(186, 202), (234, 202)]); g.flow([(186, 354), (210, 354), (210, 230), (234, 230)])
    for a, b in zip(xs, xs[1:]): g.flow([(a + w + 2, 202), (b - 4, 202)])
    gates = ["", "schema held,", "clock 100%,", "0 orphans,"]
    gates2 = ["", "78 of 78 periods", "0 duplicate keys", "5 relationships"]
    for x, a, b in zip(xs, gates, gates2):
        if a: g.label(x + 4, y + h + 8, "gate: " + a); g.label(x + 4, y + h + 22, b)
    # watermark
    g.card(538, 340, 286, 80, "load_watermark", ["one row per period: file, row count, status", "78 rows; no notebook reads it back yet"], dashed=True)
    g.flow([(606, y + h + 36), (606, 336)], dashed=True)
    g.label(612, y + h + 44, "writes")
    # serving
    g.flow([(840, 202), (870, 202)])
    g.card(874, 136, 140, 132, "Semantic model", ["sm_bts_ontime", "Direct Lake,", "gold tables only"])
    g.flow([(1016, 202), (1036, 202)])
    g.card(1040, 136, 120, 132, "Report", ["one page", "KPIs, trend,", "carriers, causes"], hl=True)
    g.card(874, 300, 286, 120, "Two Data Factory pipelines", ["pl_bts_ingest: one period, four", "notebooks chained on success", "pl_bts_backfill: calls it per period"])
    g.note(470, "Every layer boundary has a check that fails the run rather than warning. Bronze, silver and fact_flight all hold 41,829,828 rows.")
    g.note(490, "The semantic model sees only the gold tables: bronze, silver and load_watermark stay out of the presentation layer.")

def orchestration(g):
    g.title("BTS pipelines: one period at a time, and a backfill that repeats it",
            "Microsoft Fabric Data Factory. Activities chain on success, so a failed step stops the run.")
    g.box(30, 110, 376, 290, "pl_bts_backfill")
    g.card(46, 150, 140, 110, "ForEach", ["sequential, over", "a periods array", "(71 year-months)"])
    g.card(216, 150, 144, 110, "Invoke pipeline", ["pl_bts_ingest", "year + month", "waits to finish"])
    g.flow([(188, 205), (212, 205)])
    g.box(406, 110, 1170, 290, "pl_bts_ingest · ONE PERIOD · EACH STEP RUNS ON SUCCESS · SESSION TAG bts_pipeline")
    xs = [422, 614, 806, 998]; w = 156
    names = [("01 Landing", ["nb_01_landing_fetch", "fetch monthly zip"]), ("02 Bronze", ["nb_02_bronze_ingest", "load with schema"]),
             ("03 Silver", ["nb_03_silver_", "transform: type,", "clean, MERGE"]), ("04 Gold", ["nb_04_gold_build", "star schema", "+ orphan checks"])]
    for i, (x, (t, l)) in enumerate(zip(xs, names)):
        g.card(x, 150, w, 110, t, l, hl=(i == 3))
        if i:
            g.flow([(xs[i - 1] + w + 2, 205), (x - 4, 205)])
    g.flow([(362, 205), (418, 205)], dashed=True)
    g.note(320, "The four notebooks share one Spark session tag, so a run is one Spark application on F4 capacity. Each notebook retries twice, 120 s apart.")
    g.note(340, "The backfill ran 71 periods unattended in 7h 06m with zero failures; June 2026 was then loaded through the same unchanged pipeline.")

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    render("bts-fabric-pipeline", "architecture", architecture, H=520, root=root)
    render("bts-fabric-pipeline", "orchestration", orchestration, H=380, root=root)
