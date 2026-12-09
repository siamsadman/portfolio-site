"""Diagram for /projects/opensky-fabric-rti. Facts: github.com/siamsadman/opensky-fabric-rti README,
producer/opensky_producer.py and kql/. Run from the repo root: py scripts/diagrams/opensky-fabric-rti.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import render

def architecture(g):
    g.title("Live aircraft data: from the OpenSky API to Fabric Real-Time Intelligence",
            "Built and run in one session on 25 Oct 2026 on a Fabric trial. Data: OpenSky Network, non-commercial use.")
    g.card(30, 150, 168, 150, "OpenSky API", ["/states/all", "box lat 5-35,", "lon 60-100", "OAuth2 client", "credentials"])
    g.flow([(200, 225), (226, 225)])
    g.card(230, 150, 168, 150, "Python producer", ["opensky_producer.py", "polls every 60 s", "one JSON event", "per aircraft", "Event Hubs protocol"])
    g.flow([(400, 225), (438, 225)])
    g.box(424, 104, 1170, 470, "MICROSOFT FABRIC · REAL-TIME INTELLIGENCE (TRIAL)")
    g.card(442, 150, 158, 150, "Eventstream", ["es-opensky", "custom endpoint", "source", "direct ingestion"])
    g.flow([(602, 225), (628, 225)])
    g.card(632, 150, 196, 150, "Eventhouse", ["eh_opensky", "KQL table aircraft_states", "54,587 raw events", "", ""])
    g.card(632, 330, 196, 120, "aircraft_clean()", ["KQL function: typed,", "one row per aircraft", "and position time", "46,004 rows"])
    g.flow([(730, 302), (730, 326)])
    outs = [(122, "Real-Time Dashboard", ["OpenSky_Live_Dashboard", "2 tiles"]),
            (234, "Activator rule", ["rapid_descent_consistent", "1 activation recorded"]),
            (346, "Power BI Desktop", ["imported snapshot, not live", "6 DAX measures"])]
    for y, t, l in outs:
        g.card(880, y, 274, 96, t, l, hl=(y != 346), dashed=(y == 346))
        g.flow([(830, 390), (852, 390), (852, y + 48), (876, y + 48)])
    g.note(500, "Rows are ingested events, not aircraft: each poll resends aircraft with no new position, so aircraft_clean() drops 8,583 rows (about 15.7%), mostly repeats.")
    g.note(520, "Not continuous: 8 gaps longer than 90 s, up to 487 s. Activator notification delivery was not verified. Dashed card: built in Power BI Desktop from a snapshot.")

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    render("opensky-fabric-rti", "architecture", architecture, H=560, root=root)
