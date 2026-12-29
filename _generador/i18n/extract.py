import glob, json, os, re
from bs4 import BeautifulSoup, NavigableString, Comment
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from marcas import desmarcar
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(os.path.dirname(HERE)) + "/"
ATTRS = ["alt", "placeholder", "aria-label", "title"]
seen = {}
def add(s, f):
    s = re.sub(r"\s+", " ", s).strip()
    if not s or not re.search(r"[A-Za-zÁÉÍÓÚáéíóúñÑ]", s): return
    if re.fullmatch(r"(https?://|mailto:|www\.)\S+", s): return
    seen.setdefault(s, f)
for f in sorted(glob.glob(SITE + "*.html")):
    soup = BeautifulSoup(open(f).read(), "html.parser")
    desmarcar(soup)
    for t in soup.find_all(string=True):
        if isinstance(t, Comment) or t.parent.name in ("script", "style"): continue
        add(str(t), f)
    for el in soup.find_all(True):
        for a in ATTRS:
            if el.has_attr(a): add(el[a], f)
    m = soup.find("meta", attrs={"name": "description"})
    if m: add(m["content"], f)
keys = list(seen)
json.dump(keys, open(os.path.join(HERE, "strings.json"), "w"), ensure_ascii=False, indent=0)
print(len(keys), sum(len(k) for k in keys))
