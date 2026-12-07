"""Build index.html from the datasets and tools/template.html.

Usage (from the site folder):  python3 tools/build.py [path/to/datasets]
Default datasets folder: ../datasets (next to the site folder).
Needs: pandas, numpy
"""
import json, pathlib, sys
import numpy as np
import pandas as pd

root = pathlib.Path(__file__).resolve().parent.parent
data_dir = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root.parent / "datasets"
MONTHS = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

def agg_block(g, measures):
    out = {}
    for m, kind in measures.items():
        s = g[m]
        out[m + "|count"] = s.count()
        if kind == "id":
            out[m + "|distinct"] = s.nunique()
        else:
            out[m + "|sum"] = s.sum(); out[m + "|avg"] = s.mean(); out[m + "|median"] = s.median()
            out[m + "|min"] = s.min(); out[m + "|max"] = s.max()
    return {k: round(float(v), 4) for k, v in out.items()}

def hist(s, bins=10):
    s = s.dropna()
    hi = float(s.quantile(0.99)); lo = float(s.min())
    if s.nunique() <= 12:
        vc = s.value_counts().sort_index()
        return {f"{v:g}": int(c) for v, c in vc.items()}
    edges = np.linspace(lo, hi, bins + 1)
    clipped = s.clip(upper=hi)
    counts, _ = np.histogram(clipped, bins=edges)
    lab = lambda x: f"{x:,.0f}" if abs(hi) >= 10 else f"{x:.2f}"
    res = {}
    for i, c in enumerate(counts):
        key = f"{lab(edges[i])}–{lab(edges[i+1])}" + ("+" if i == bins - 1 else "")
        res[key] = int(c)
    return res

def build(df, measures, dims, order=None):
    order = order or {}
    out = {"n": len(df), "groups": {"none": agg_block(df, measures)}, "hist": {}}
    for dm in dims:
        groups = {str(k): agg_block(g, measures) for k, g in df.groupby(dm, sort=True)}
        if dm in order:
            groups = {k: groups[k] for k in order[dm] if k in groups}
        out["groups"][dm] = groups
    for m, kind in measures.items():
        if kind == "num":
            out["hist"][m] = hist(df[m])
    return out

data = {}

# Level 1: IT Help Desk
h = pd.read_csv(data_dir / "it-help-desk.csv")
data["helpdesk"] = build(h, {"ticket": "id", "requestor": "id", "daysOpen": "num"},
    ["RequestorSeniority", "ITOwner", "FiledAgainst", "TicketType", "Severity", "Priority", "Satisfaction"])

# Level 2: Soda sales (Date is DD-MM-YYYY)
s = pd.read_csv(data_dir / "soda-sales.csv")
dt = pd.to_datetime(s["Date"], dayfirst=True)
s["Month"] = dt.dt.month.map(lambda m: MONTHS[m - 1])
s["Quarter"] = "Q" + dt.dt.quarter.astype(str)
data["soda"] = build(s, {"Revenue": "num", "Units Sold": "num", "Price per Unit": "num", "Expenses": "num"},
    ["Retailer", "Region", "State", "Beverage Brand", "Month", "Quarter"], {"Month": MONTHS})

# Level 3: Superstore (Order Date is DD/MM/YYYY)
u = pd.read_csv(data_dir / "superstore.csv", encoding="utf-8-sig")
od = pd.to_datetime(u["Order Date"], dayfirst=True)
u["Quarter"] = "Q" + od.dt.quarter.astype(str)
u["Year"] = od.dt.year.astype(str)
data["superstore"] = build(u, {"Sales": "num", "Profit": "num", "Quantity": "num", "Discount": "num", "Order ID": "id"},
    ["Segment", "Category", "Sub-Category", "Region", "State", "Ship Mode", "Quarter", "Year"])

js = json.dumps(data, separators=(",", ":")).replace("<", "\\u003c")
tpl = (root / "tools" / "template.html").read_text(encoding="utf-8")
(root / "index.html").write_text(tpl.replace("__DATA__", js), encoding="utf-8")
print("Wrote index.html,", len(js) // 1024, "KB of data")
