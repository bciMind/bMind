from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).parent / "figures"
OUT.mkdir(exist_ok=True)
FONT = "/usr/share/fonts/truetype/artifacts/ibm-plex-sans/IBMPlexSans_400Regular.ttf"
BOLD = "/usr/share/fonts/truetype/artifacts/ibm-plex-sans/IBMPlexSans_700Bold.ttf"
MONO = "/usr/share/fonts/truetype/artifacts/dm-mono/DMMono_400Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def center(draw, x, y, text, f, fill):
    box = draw.textbbox((0, 0), text, font=f)
    draw.text((x - (box[2] - box[0]) / 2, y - (box[3] - box[1]) / 2), text, font=f, fill=fill)


def base(width, height, title, tag):
    im = Image.new("RGB", (width, height), (8, 15, 27))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, width, height), fill="#09111e")
    d.text((20, 12), tag, font=font(MONO, 11), fill="#41d9e5")
    d.text((20, 32), title, font=font(BOLD, 20), fill="#f2f5f8")
    d.line((20, 65, width - 20, 65), fill="#34445a", width=1)
    return im, d


def node(draw, x, y, width, height, tag, title, subtitle, accent):
    draw.rounded_rectangle((x, y, x + width, y + height), radius=9,
                           fill="#111d2c", outline=accent, width=2)
    draw.text((x + 8, y + 7), tag, font=font(MONO, 9), fill=accent)
    title_size = 12 if len(title) > 15 else 14
    center(draw, x + width / 2, y + 34, title,
           font(BOLD, title_size), "#f1f5f9")
    subtitle_size = 8 if len(subtitle) > 21 else 9
    center(draw, x + width / 2, y + height - 12, subtitle,
           font(FONT, subtitle_size), "#bac6d3")


def arrow(draw, a, b, color="#7690a9"):
    draw.line((a[0], a[1], b[0], b[1]), fill=color, width=2)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    n = 6
    p1 = (b[0] - n * math.cos(ang - .5), b[1] - n * math.sin(ang - .5))
    p2 = (b[0] - n * math.cos(ang + .5), b[1] - n * math.sin(ang + .5))
    draw.polygon((b, p1, p2), fill=color)


# Compact, page-width diagram. A single image pixel is one CSS pixel in the PDF.
im, d = base(600, 300, "De la frase al grafo y de vuelta", "LLUZ3 / PROPUESTA DE ARQUITECTURA")
xs = [10, 157, 304, 451]
w, h = 139, 72
top = [
    ("01 ENTRADA", "ROOTLING", "bytes originales", "#41d9e5"),
    ("02 FRAGMENTOS", "SCRIBAL_RITES", "span + procedencia", "#72d9c0"),
    ("03 LECTURAS", "MODEL_L", "candidatas + dudas", "#c6a9ff"),
    ("04 RELACIONES", "L3 / BeMADS", "léxico · wiki · grafo", "#f67fbe"),
]
for x, values in zip(xs, top):
    node(d, x, 82, w, h, *values)
for i in range(3):
    arrow(d, (xs[i] + w + 2, 118), (xs[i + 1] - 3, 118))
# The return path continues below into human review.
d.line((520, 154, 520, 177), fill="#41d9e5", width=2)
d.line((520, 177, 80, 177), fill="#41d9e5", width=2)
d.line((80, 177, 80, 194), fill="#41d9e5", width=2)
bottom = [
    ("05 REVISIÓN", "aceptación humana", "propuesta ≠ estado", "#41d9e5"),
    ("06 PERMISO", "grant acotado", "sujeto · alcance · plazo", "#72d9c0"),
    ("07 EJECUCIÓN", "COMLANG", "tarea con límites", "#c6a9ff"),
    ("08 RECIBO", "evidencia", "resultado + origen", "#f67fbe"),
]
for x, values in zip(xs, bottom):
    node(d, x, 194, w, h, *values)
for i in range(3):
    arrow(d, (xs[i] + w + 2, 230), (xs[i + 1] - 3, 230))
d.text((20, 278), "Un candidato no cambia el estado ni ejecuta sin permiso vigente.",
       font=font(MONO, 9), fill="#9ab0c2")
im.save(OUT / "l3_flow.png", optimize=True)

im, d = base(600, 250, "La palabra entra por varias puertas", "ABSTRACCIÓN / EJEMPLO DE CONSULTA")
xs = [10, 157, 304, 451]
items = [
    ("ENTRADA", "abstracción", "forma · ES", "#41d9e5"),
    ("WIKIPEDIA", "desambiguar", "filosofía · informática", "#c6a9ff"),
    ("WIKIDATA", "Q673661 / Q224055", "dos lecturas registradas", "#f67fbe"),
    ("PISTA NUEVA", "río → extracción", "reduce ambigüedad", "#72d9c0"),
]
for x, (tag, title, subtitle, accent) in zip(xs, items):
    node(d, x, 91, 139, 84, tag, title, subtitle, accent)
for i in range(3):
    arrow(d, (xs[i] + 141, 133), (xs[i + 1] - 3, 133))
d.rounded_rectangle((25, 190, 575, 226), radius=7,
                     fill="#172235", outline="#34445a", width=1)
center(d, 300, 208, "sin contexto: conservar lecturas o preguntar",
       font(MONO, 10), "#d7e5ef")
im.save(OUT / "abstraction_paths.png", optimize=True)

# English-language figures used by the translated report.
im, d = base(600, 300, "From sentence to graph and back", "LLUZ3 / PROPOSED ARCHITECTURE")
xs = [10, 157, 304, 451]
w, h = 139, 72
top = [
    ("01 INPUT", "ROOTLING", "original bytes", "#41d9e5"),
    ("02 FRAGMENTS", "SCRIBAL_RITES", "span + provenance", "#72d9c0"),
    ("03 READINGS", "MODEL_L", "candidates + doubts", "#c6a9ff"),
    ("04 RELATIONS", "L3 / BeMADS", "lexicon · wiki · graph", "#f67fbe"),
]
for x, values in zip(xs, top):
    node(d, x, 82, w, h, *values)
for i in range(3):
    arrow(d, (xs[i] + w + 2, 118), (xs[i + 1] - 3, 118))
d.line((520, 154, 520, 177), fill="#41d9e5", width=2)
d.line((520, 177, 80, 177), fill="#41d9e5", width=2)
d.line((80, 177, 80, 194), fill="#41d9e5", width=2)
bottom = [
    ("05 REVIEW", "human acceptance", "proposal ≠ state", "#41d9e5"),
    ("06 PERMISSION", "bounded grant", "subject · scope · term", "#72d9c0"),
    ("07 EXECUTION", "COMLANG", "bounded task", "#c6a9ff"),
    ("08 RECEIPT", "evidence", "result + origin", "#f67fbe"),
]
for x, values in zip(xs, bottom):
    node(d, x, 194, w, h, *values)
for i in range(3):
    arrow(d, (xs[i] + w + 2, 230), (xs[i + 1] - 3, 230))
d.text((20, 278), "A candidate changes no state and executes nothing without current permission.",
       font=font(MONO, 9), fill="#9ab0c2")
im.save(OUT / "l3_flow_en.png", optimize=True)

im, d = base(600, 250, "A word enters through several doors", "ABSTRACTION / QUERY EXAMPLE")
xs = [10, 157, 304, 451]
items = [
    ("INPUT", "abstraction", "form · ES", "#41d9e5"),
    ("WIKIPEDIA", "disambiguation", "philosophy · computing", "#c6a9ff"),
    ("WIKIDATA", "Q673661 / Q224055", "two recorded readings", "#f67fbe"),
    ("NEW CLUE", "river → extraction", "reduces ambiguity", "#72d9c0"),
]
for x, (tag, title, subtitle, accent) in zip(xs, items):
    node(d, x, 91, 139, 84, tag, title, subtitle, accent)
for i in range(3):
    arrow(d, (xs[i] + 141, 133), (xs[i + 1] - 3, 133))
d.rounded_rectangle((25, 190, 575, 226), radius=7,
                     fill="#172235", outline="#34445a", width=1)
center(d, 300, 208, "without context: keep readings or ask",
       font(MONO, 10), "#d7e5ef")
im.save(OUT / "abstraction_paths_en.png", optimize=True)
