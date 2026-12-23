"""Joins the pictures into README.md. Run after build.py; raise V so GitHub shows the new ones."""
import pathlib, re, sys, html
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from coaches import COACHES
from scenes2 import POSTS
V = 1
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://akshatinnovate-png.github.io/PortfolioWeb/"
def pic(n, link, w="100%", alt=None):
    a = alt or html.unescape(re.search("<title>(.*?)</title>", (ROOT / "train" / f"{n}.svg").read_text(encoding="utf-8"))[1])
    return f'<a href="{link}"><img align="top" width="{w}" src="train/{n}.svg?v={V}" alt="{html.escape(a)}"></a>'
o = [pic("01-platform", SITE), pic("02-ticket", SITE + "30-seconds.html"), pic("03-first-light", SITE + "#lab"), pic("04-window", SITE + "#about"), pic("05-arrivals", SITE + "#wins"), pic("06-pantry", SITE + "blog/funded-before-it-exists.html"), pic("07-portrait", SITE + "#about"), pic("08-boarding", SITE + "#work")]
for i, (k, name, *_, live, code) in enumerate(COACHES):
    o.append(pic(f"c{i + 1:02d}-{k}", live or code))
    o.append(pic("plate-open", live, "50%", f"Open {name}") + pic("plate-code", code, "50%", f"The code for {name}") if live else pic("plate-code-wide", code, "100%", f"See the code for {name}"))
for f in sorted((ROOT / "train").glob("g?-*.svg")):
    o.append(pic(f.stem, "https://akshatinnovate-png.github.io/CarbonRouteX/" if "carbon" in f.stem else SITE + "#work"))
o += [pic("10-engine", SITE), pic("11-lab", SITE + "#research"), pic("12-chart", SITE + "#wins"), pic("13-crew", SITE + "#research"), pic("14-route", SITE + "#about"), pic("15-papers", SITE + "archive.html"), pic("16-asteroids", SITE + "#research"), pic("17-luggage", SITE + "blog.html")]
o += [pic(f"b{i + 1}-{b[0]}", f"{SITE}blog/{b[3]}.html", "50%") for i, b in enumerate(POSTS)]
o += [pic("18-sunrise", SITE), pic("sign-portfolio", SITE), pic("sign-30", SITE + "30-seconds.html", "50%"), pic("sign-blog", SITE + "blog.html", "50%"), pic("sign-linkedin", "https://www.linkedin.com/in/akshat-sarkar-533920436/", "50%"), pic("sign-email", re.search(r"mailto:[^\"]+", (ROOT / "tools" / "email.txt").read_text())[0], "50%"), pic("19-tail", SITE)]
(ROOT / "README.md").write_text('<p align="center">' + "".join(o) + "</p>\n\n<!-- The night train. Drawn by tools/build.py, joined by tools/readme.py. -->\n", encoding="utf-8")
print(len(o), "rows")
