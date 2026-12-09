"""Shared top strip for the three Olist Power BI pages."""
def strip(g, model="star schema"):
    items = ["Olist CSVs (Kaggle)", "Python (pandas) cleaning", "SQL Server (Docker)", model, "Power BI Desktop"]
    x = 46; w = 206; y = 102
    for i, t in enumerate(items):
        g.card(x + i * 226, y, w, 44, t, [], hl=(i == 4))
        if i: g.flow([(x + i * 226 - 18, y + 22), (x + i * 226 - 4, y + 22)])
