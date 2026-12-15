"""Pictures for /projects/powerbi-report-kit. Facts: github.com/siamsadman/powerbi-report-kit (README,
kit/start-here.md, kit/findings.md). Draws the light and dark diagram. The page's title and card
pictures (hero-dark.png, card-dark.png) are made by hand, not by this script.
Run from the repo root: .venv\\Scripts\\python.exe scripts\\diagrams\\powerbi-report-kit.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import render

SLUG = "powerbi-report-kit"


def how_it_works(g):
    g.title("How the kit works: the AI does the work, the user decides between the steps",
            "Report Kit for Power BI 0.9. Reports are written as Power BI project files (PBIP), with no MCP server.")
    w, gap, y, h = 162, 33.6, 142, 138
    xs = [30 + i * (w + gap) for i in range(6)]
    cards = [("You bring", ["a question", "Excel or CSV files", "your own formulas", "and rules"]),
             ("1  Plan", ["asks who reads it", "checks the data", "saves your rules", "writes plan.md"]),
             ("2  Design", ["lists 20 to 40 ideas", "draws 3 or 4 outlines,", "then 3 or 4 designs", "of the chosen one"]),
             ("3  Build", ["data model first,", "then page by page", "as plain text files"]),
             ("4  Check", ["totals against source", "pictures of the pages", "other filter choices", "new data"]),
             ("Finished report", ["opens in", "Power BI Desktop,", "yours to change"])]
    for i, (x, (t, l)) in enumerate(zip(xs, cards)):
        g.card(x, y, w, h, t, l, hl=(i == 5))
        if i: g.flow([(xs[i - 1] + w + 2, y + h / 2), (x - 4, y + h / 2)])
    for i, t in ((1, "YOU AGREE THE PLAN"), (2, "YOU PICK BOTH"), (3, "YOU SEE EACH PAGE")):
        g.label(xs[i] + w / 2, y - 16, t, anchor="mm", col="A")
    ky, kh = 356, 92
    x0, x1 = xs[1], xs[4] + w
    g.box(x0, ky, x1, ky + kh, "THE KIT: A FOLDER THE AI READS")
    cw = (x1 - x0) / 4
    for i, (n, t) in enumerate((("160", "guides"), ("5", "sample projects"), ("12", "scripts"), ("45", "known problems"))):
        x = x0 + 16 + i * cw
        g.d.text(g.P(x, ky + 36), n, font=g.fT, fill=g.c["T"])
        g.d.text(g.P(x, ky + 64), t, font=g.fB, fill=g.c["B"])
    for i in (1, 2, 3, 4):
        x = xs[i] + (w / 2 if i < 4 else 34)
        g.flow([(x, ky - 3), (x, y + h + 5)], accent=False)
    x = xs[4] + w - 30
    g.flow([(x, y + h + 3), (x, ky - 4)], dashed=True)
    g.label(x + 14, 308, "what went wrong", col="A"); g.label(x + 14, 323, "becomes a new rule", col="A")


if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    render(SLUG, "how-it-works", how_it_works, H=480, root=root)
