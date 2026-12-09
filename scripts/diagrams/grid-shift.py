"""Diagram for /projects/grid-shift (repo ember-fabric-app). Facts: the repo README and
warehouse/01_mart_schema.sql. Run from the repo root: py scripts/diagrams/grid-shift.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import render

def architecture(g):
    g.title("Grid Shift: from open data to a Fabric App",
            "Microsoft Fabric, built on a trial capacity. Data: Ember Electricity Data (CC BY 4.0).")
    xs = [30, 258, 486, 714, 942]; w = 196; y = 120; h = 132
    cards = [("Ember CSVs", ["yearly: 104,241 rows", "monthly: 181,459 rows", "224 / 99 areas"]),
             ("Dataflow Gen2", ["df_ember_load", "Power Query M", "stg_yearly, stg_monthly"]),
             ("Warehouse", ["wh_grid_shift", "T-SQL CTAS, schema mart", "4 dims, 2 facts"]),
             ("Semantic model", ["sm_grid_shift", "Direct Lake on OneLake", "6 relationships, 22 measures"]),
             ("Fabric App", ["grid-shift (preview)", "React + TypeScript, Rayfin", "Overview and Monthly views"])]
    for i, (x, (t, l)) in enumerate(zip(xs, cards)):
        g.card(x, y, w, h, t, l, hl=(i == 4))
        if i: g.flow([(xs[i - 1] + w + 2, y + h / 2), (x - 4, y + h / 2)])
    g.card(486, 280, 196, 112, "mart tables", ["dim_source, dim_area,", "dim_year, dim_date,", "fact_generation_yearly,", "fact_generation_monthly"], step=17)
    g.rel([(584, y + h), (584, 280)], dashed=True)
    g.card(942, 280, 196, 96, "App database", ["Fabric SQL", "per-user watchlist notes"])
    g.flow([(1040, y + h + 4), (1040, 276)]); g.flow([(1040, 276), (1040, y + h + 4)])
    g.note(414, "Definitions sync to GitHub through Fabric Git integration (branch \"fabric\"). Every number in the app is read from sm_grid_shift measures. No mock data.")
    g.note(434, "Summary sources such as Clean, Fossil and Total are never summed with individual fuels.")

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    render("grid-shift", "architecture", architecture, H=470, root=root)
