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
    for sp in soup.select("span[data-marca-txt]"):
        sp.unwrap()
    for em in soup.select("em[data-marca]"):  # formato anterior
        del em["data-marca"]; del em["translate"]
        em["class"] = [c for c in em.get("class", []) if c != "notranslate"] or None
        if em["class"] is None: del em["class"]
    soup.smooth()

def _span(soup, txt=None):
    sp = soup.new_tag("span", attrs={"translate": "no", "class": "notranslate", "data-marca": ""})
    if txt is not None: sp.string = txt
    return sp

def marcar(soup):
    desmarcar(soup)
    # "APPro <em>ERP</em>" (título del hero y similares): un solo span alrededor de los dos, sin tocar el <em>.
    for em in soup.find_all("em"):
        prev = em.previous_sibling
        if em.get_text() == "ERP" and isinstance(prev, NavigableString) and str(prev).endswith("APPro "):
            antes = str(prev)[:-len("APPro ")]
            sp = _span(soup); prev.replace_with(sp)
            if antes: sp.insert_before(antes)
            sp.append("APPro "); sp.append(em.extract())
    for t in list(soup.find_all(string=MARCA)):
        if isinstance(t, Comment) or any(p.name in SALTAR for p in t.parents): continue
        if t.find_parent(attrs={"translate": "no"}): continue
        partes = [p for p in MARCA.split(str(t)) if p]
        if len(partes) == 1:
            sp = _span(soup, partes[0]); t.replace_with(sp); continue
        # Texto con la marca en el medio: todo en un span contenedor, para que en botones con flex y gap
        # (".btn") siga siendo un solo elemento y no aparezcan espacios de más.
        cont = soup.new_tag("span", attrs={"data-marca-txt": ""})
        for p in partes: cont.append(_span(soup, p) if MARCA.fullmatch(p) else NavigableString(p))
        t.replace_with(cont)
