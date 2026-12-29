"""Marcas que el traductor del navegador no tiene que traducir: APPro ERP, SophIA y BraVo.
Se envuelven en <span translate="no" class="notranslate" data-marca> en las páginas ES y PT.
apply.py y extract.py las sacan (desmarcar) antes de leer los textos, para que las cadenas no se partan."""
import re
from bs4 import NavigableString, Comment
MARCA = re.compile(r"(APPro ERP|SophIA|BraVo)")
SALTAR = {"script", "style", "title", "textarea", "option", "head", "noscript"}

def desmarcar(soup):
    for sp in soup.select("span[data-marca]"):
        sp.unwrap()
    for em in soup.select("em[data-marca]"):
        del em["data-marca"]; del em["translate"]
        em["class"] = [c for c in em.get("class", []) if c != "notranslate"] or None
        if em["class"] is None: del em["class"]
    soup.smooth()

def _span(soup, txt):
    sp = soup.new_tag("span", attrs={"translate": "no", "class": "notranslate", "data-marca": ""}); sp.string = txt; return sp

def marcar(soup):
    desmarcar(soup)
    # "APPro <em>ERP</em>" (título del hero y similares)
    for em in soup.find_all("em"):
        prev = em.previous_sibling
        if em.get_text() == "ERP" and isinstance(prev, NavigableString) and str(prev).endswith("APPro "):
            em["translate"] = "no"; em["class"] = em.get("class", []) + ["notranslate"]; em["data-marca"] = ""
            antes = str(prev)[:-len("APPro ")]
            nuevo = _span(soup, "APPro ")
            prev.replace_with(nuevo)
            if antes: nuevo.insert_before(antes)
    for t in list(soup.find_all(string=MARCA)):
        if isinstance(t, Comment) or any(p.name in SALTAR for p in t.parents): continue
        if t.find_parent(attrs={"translate": "no"}): continue
        partes = MARCA.split(str(t)); ancla = t
        nuevos = [_span(soup, p) if MARCA.fullmatch(p) else NavigableString(p) for p in partes if p]
        for n in nuevos: ancla.insert_before(n)
        t.extract()
