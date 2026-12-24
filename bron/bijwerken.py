"""Zet de vragen uit deze map in index.html en controleert ze. Gebruik: python3 bron/bijwerken.py"""
import collections, json, pathlib, subprocess, sys

HIER = pathlib.Path(__file__).resolve().parent
INDEX = HIER.parent / "index.html"
MINIMUM = 500

js = lambda x: json.dumps(x, ensure_ascii=False).replace("<", "\\u003c")
lees = lambda naam: (HIER / naam).read_text(encoding="utf8").strip().split("\n")

std = subprocess.run([sys.executable, HIER / "vragen-bron.py"], stdout=subprocess.PIPE, check=True, encoding="utf8").stdout.strip()
nl = json.loads(std[len("const STD = "):-1])
fr = [r.split("|") for r in lees("vragen-fr.txt")]
vlag = [r.split("|") for r in lees("vlaggen-bron.txt")]

fouten = []
if len(nl) != len(fr):
    fouten.append(f"{len(nl)} Nederlandse en {len(fr)} Franse regels")
for a, f in zip(nl, fr):
    for naam, r in (("NL", a[1:]), ("FR", f)):
        if len(r) != 5 or len(set(r[1:])) != 4 or not all(r):
            fouten.append(f"{naam}: {r}")
for r in vlag:
    if len(r) != 11 or len(set(r[2:6])) != 4 or len(set(r[7:])) != 4 or not (INDEX.parent / "vlaggen" / (r[0] + ".svg")).exists():
        fouten.append(f"vlag: {r}")
dubbel = [k for k, n in collections.Counter((r[0], r[1]) for r in vlag).items() if n > 1]
if dubbel:
    fouten.append(f"dubbele vlagvragen: {dubbel}")
if fouten:
    sys.exit("\n".join(fouten))

html = INDEX.read_text(encoding="utf8")

def vervang(begin, einde, nieuw):
    global html
    i = html.index(begin)
    html = html[:i] + nieuw + html[html.index(einde, i) + len(einde):]

vervang("const STD = [", "\n];", std)
vervang("const STD_FR = {", "};\n", "const STD_FR = " + js({a[1]: f for a, f in zip(nl, fr)}) + ";\n")
vervang("const VLAG = [", "\n];", "const VLAG = [\n" + ",\n".join(js(r) for r in vlag) + "\n];")
INDEX.write_text(html, encoding="utf8")

telling = collections.Counter(a[0] for a in nl)
telling["Vlaggen"] = len(vlag) + html[html.index("const PICS = ["):html.index("].map(([c, ...a])")].count("\n  [")
for cat, n in telling.items():
    print(f"{n:5} {cat}" + ("" if n >= MINIMUM else f"  (minder dan {MINIMUM})"))
print(f"{sum(telling.values()):5} samen")
