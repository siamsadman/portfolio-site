"""Shared drawing helpers for the site's project diagrams (see CLAUDE.md, "Project diagrams").
Each scripts/diagrams/<slug>.py builds one or more diagrams with these helpers and writes
public/projects/<slug>/<name>_light.png and _dark.png."""
import math, os
from PIL import Image, ImageDraw, ImageFont

THEMES = {
    # site tokens from app/globals.css (.dark and :root)
    "dark":  dict(BG="#0b1220", CARD="#101a2e", BORDER="#2a3a5c", T="#e6edf7", B="#9db0c8", D="#5b7197", A="#5eead4", LN="#5b7197"),
    "light": dict(BG="#eef2f8", CARD="#ffffff", BORDER="#c5d0e0", T="#0b1220", B="#33425c", D="#556580", A="#0f766e", LN="#7e90ad"),
}
FONT_DIR = os.environ.get("INTER_DIR", "/usr/share/fonts/opentype/inter/")
# Windows fallback: the Inter variable font installed in Windows, used when the OTF files are not found
VARIABLE_FONT = os.path.join(os.environ.get("WINDIR", "C:/Windows"), "Fonts", "Inter-VariableFont_slnt,wght.ttf")
S = 2  # drawn and saved at 2x (2400 px wide) so text stays sharp when enlarged


def inter(weight, size):
    """Inter at a weight name (Regular, Medium, SemiBold) and a size on the 1200-wide canvas."""
    static = os.path.join(FONT_DIR, f"Inter-{weight}.otf")
    if os.path.exists(static):
        return ImageFont.truetype(static, int(size * S))
    font = ImageFont.truetype(VARIABLE_FONT, int(size * S))
    font.set_variation_by_name(weight)
    return font


class Diagram:
    def __init__(self, theme, W=1200, H=620):
        self.c = THEMES[theme]; self.W, self.H = W, H
        self.im = Image.new("RGB", (W * S, H * S), self.c["BG"])
        self.d = ImageDraw.Draw(self.im)
        self.fT = inter("SemiBold", 20); self.fS = inter("Regular", 12.5)
        self.fH = inter("SemiBold", 14.5); self.fB = inter("Regular", 12)
        self.fL = inter("Medium", 10.5)

    def P(self, *v): return [x * S for x in v]

    def title(self, t, sub):
        self.d.text(self.P(46, 34), t, font=self.fT, fill=self.c["T"])
        self.d.text(self.P(46, 66), sub, font=self.fS, fill=self.c["B"])

    def card(self, x, y, w, h, title, lines=(), hl=False, dashed=False, step=19):
        c = self.c
        self.d.rounded_rectangle(self.P(x, y, x + w, y + h), radius=10 * S, fill=c["CARD"],
                                 outline=None if dashed else (c["A"] if hl else c["BORDER"]),
                                 width=(2 if hl else 1) * S)
        if dashed:
            self.dash([(x + 8, y), (x + w - 8, y)], c["D"], 1.2, 4); self.dash([(x + 8, y + h), (x + w - 8, y + h)], c["D"], 1.2, 4)
            self.dash([(x, y + 8), (x, y + h - 8)], c["D"], 1.2, 4); self.dash([(x + w, y + 8), (x + w, y + h - 8)], c["D"], 1.2, 4)
        self.d.text(self.P(x + 14, y + 12), title, font=self.fH, fill=c["T"])
        for i, l in enumerate(lines):
            self.d.text(self.P(x + 14, y + 35 + i * step), l, font=self.fB, fill=c["B"])

    def box(self, x0, y0, x1, y1, label=None):
        self.d.rounded_rectangle(self.P(x0, y0, x1, y1), radius=12 * S, outline=self.c["BORDER"], width=S)
        if label: self.d.text(self.P(x0 + 16, y0 + 12), label, font=self.fL, fill=self.c["D"])

    def head(self, x1, y1, x2, y2, col):
        a = math.atan2(y2 - y1, x2 - x1); L = 9
        pts = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
        self.d.polygon([(px * S, py * S) for px, py in pts], fill=col)

    def dash(self, pts, col, w=1.6, dash=6):
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            L = math.hypot(x2 - x1, y2 - y1) or 1; n = int(L // (dash * 2)) + 1
            for i in range(n):
                a = i * 2 * dash / L; b = min((i * 2 + 1) * dash / L, 1)
                if a >= 1: break
                self.d.line(self.P(x1 + (x2 - x1) * a, y1 + (y2 - y1) * a, x1 + (x2 - x1) * b, y1 + (y2 - y1) * b), fill=col, width=int(w * S))

    def flow(self, pts, dashed=False, arrow=True, accent=True, w=None):
        """A connector through the given points. Accent + arrowhead = data flow; plain = relationship."""
        col = self.c["A"] if accent else self.c["LN"]; w = w or (2.5 if accent else 1.6)
        if dashed: self.dash(pts, col, w)
        else: self.d.line([(x * S, y * S) for x, y in pts], fill=col, width=int(w * S), joint="curve")
        if arrow: self.head(*pts[-2], *pts[-1], col)

    def rel(self, pts, dashed=False): self.flow(pts, dashed=dashed, arrow=False, accent=False)

    def label(self, x, y, t, anchor="la", col="D"):
        self.d.text(self.P(x, y), t, font=self.fL, fill=self.c[col], anchor=anchor)

    def note(self, y, t): self.d.text(self.P(46, y), t, font=self.fB, fill=self.c["B"])

    def save(self, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        self.im.save(path, optimize=True)


def render(slug, name, build, W=1200, H=620, root="."):
    """Draw build(diagram) in both themes to public/projects/<slug>/<name>_{light,dark}.png."""
    for theme in ("light", "dark"):
        g = Diagram(theme, W, H); build(g)
        g.save(os.path.join(root, "public", "projects", slug, f"{name}_{theme}.png"))
