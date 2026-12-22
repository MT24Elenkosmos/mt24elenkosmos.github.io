"""Build ethos/index.html from tools/certificates.json.

To add a certificate: edit certificates.json (put its PDF, if any, in
assets/certificates/), then run  python3 tools/build_ethos.py
It also pictures each new PDF for the viewer (needs pdftoppm and Pillow), and
stamps every page with the current site.css and site.js, so a browser never
pairs a new page with an old file. Run it after changing either.
"""
import hashlib
import io
import json
import math
import re
import subprocess
from html import escape
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent


def link(item):
    """'Verify' opens the issuer's record; 'View' opens the certificate file."""
    name = f'<span class="sr"> {escape(item["title"])}</span>'
    if "verify" in item:
        return f'<a href="{escape(item["verify"])}">Verify{name}</a>'
    if "file" in item:
        return f'<a class="view" href="/assets/certificates/{item["file"]}">View{name}</a>'
    return ""


def seal(count):
    """A small orbit with one planet for every part of the certificate."""
    dots = "".join(
        f'<circle cx="{32 + 25 * math.sin(2 * math.pi * i / count):.1f}" cy="{32 - 25 * math.cos(2 * math.pi * i / count):.1f}" r="3.6" fill="#22e6d4"/>'
        for i in range(count)
    )
    centre = f'<text x="32" y="32">{count}</text>' if count else '<circle cx="32" cy="32" r="6" fill="#f4f8fc"/>'
    return f'<svg class="seal" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="25" fill="none" stroke="#3a5078" stroke-width="1.6"/>{dots}{centre}</svg>'


def card(c):
    parts = c.get("parts", [])
    toggle = panel = ""
    if parts:
        toggle = f'<button class="toggle" type="button" aria-expanded="false">{len(parts)} {c["unit"]}<span class="sr"> in {escape(c["title"])}</span></button>'
        rows = "\n".join(
            f'<li><span>{escape(p["title"])}{"<small>" + p["date"] + "</small>" if "date" in p else ""}</span>{link(p)}</li>'
            for p in parts
        )
        panel = f'\n<div class="panel" hidden="until-found"><ul>\n{rows}\n</ul></div>'
    return f"""<article class="card">
<div class="card-top">{seal(len(parts))}<div>
<h3>{escape(c["title"])}</h3>
<p class="issuer">{escape(c["issuer"])}</p>
<p class="meta">{escape(c["meta"])}</p>
</div></div>
<div class="card-foot">{toggle}{link(c)}</div>{panel}
</article>"""


def group(g):
    cards = "\n".join(card(c) for c in g["certificates"])
    return f"""<section class="group">
<div class="wrap">
<h2>{escape(g["title"])}</h2>
<p class="prose">{escape(g["note"])}</p>
<div class="cards">
{cards}
</div>
</div>
</section>"""


for pdf in (ROOT / "assets/certificates").glob("*.pdf"):
    if not pdf.with_suffix(".webp").exists():
        png = subprocess.run(["pdftoppm", "-scale-to-x", "1600", "-scale-to-y", "-1", "-singlefile", "-png", pdf], capture_output=True, check=True).stdout
        Image.open(io.BytesIO(png)).save(pdf.with_suffix(".webp"), quality=82, method=6)

groups = json.loads((ROOT / "tools/certificates.json").read_text(encoding="utf-8"))
template = (ROOT / "tools/ethos.template").read_text(encoding="utf-8")
page = template.replace("<!-- certificates -->", "\n\n".join(group(g) for g in groups))
(ROOT / "ethos/index.html").write_text(page, encoding="utf-8")

for path in ("index.html", "signature/index.html", "ethos/index.html"):
    text = (ROOT / path).read_text(encoding="utf-8")
    for name in ("site.css", "site.js"):
        stamp = hashlib.sha256((ROOT / "assets" / name).read_bytes()).hexdigest()[:8]
        text = re.sub(rf"/assets/{name}[^\"]*", f"/assets/{name}?v={stamp}", text)
    (ROOT / path).write_text(text, encoding="utf-8")
