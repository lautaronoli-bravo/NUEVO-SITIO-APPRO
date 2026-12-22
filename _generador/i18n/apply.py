import glob, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib2 import SITE_URL
from seo import DESC_PT
from bs4 import BeautifulSoup, NavigableString, Comment
sys.path.insert(0, os.path.dirname(__file__))
SITE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + "/"; PT = SITE + "pt/"
todo = json.load(open(os.path.join(os.path.dirname(__file__), "todo.json")))
T = {}
for _f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "tr*.py"))):
    T.update(__import__(os.path.basename(_f)[:-3]).T)
M = {todo[i]: v for i, v in T.items() if 0 <= i < len(todo)}
ATTRS = ["alt", "placeholder", "aria-label", "title"]
norm = lambda s: re.sub(r"\s+", " ", s).strip()
UK = {"cookies-uk.html", "privacidad-uk.html"}
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from seo import NO_PT
os.makedirs(PT, exist_ok=True)
missing = set()
for f in sorted(glob.glob(SITE + "*.html")):
    fn = os.path.basename(f)
    if fn in NO_PT: continue  # páginas nuevas sin traducción PT aún
    soup = BeautifulSoup(open(f).read(), "html.parser")
    if True:
        soup.html["lang"] = "pt-BR"
        if fn in UK and soup.find("article"): soup.find("article")["lang"] = "en"
        for t in list(soup.find_all(string=True)):
            if isinstance(t, Comment) or t.parent.name in ("script", "style"): continue
            k = norm(str(t))
            if k in M:
                lead = re.match(r"\s*", str(t)).group(); trail = re.search(r"\s*$", str(t)).group()
                t.replace_with(NavigableString(lead + M[k] + trail))
            elif k and re.search(r"[a-záéíóúñ]{3}", k): missing.add(k)
        for el in soup.find_all(True):
            for a in ATTRS:
                if el.has_attr(a) and norm(el[a]) in M and not (el.name in ("span","a") and el.parent and "idioma" in (el.parent.get("class") or [])):
                    el[a] = M[norm(el[a])]
        m = soup.find("meta", attrs={"name": "description"})
        if m and fn in DESC_PT: m["content"] = DESC_PT[fn]
        elif m and norm(m["content"]) in M: m["content"] = M[norm(m["content"])]
        # Tarjeta al compartir en portugués: título, descripción, imagen, URL e idioma.
        def og(prop, val):
            t = soup.find("meta", attrs={"property": prop})
            if t: t["content"] = val
        if soup.title: og("og:title", soup.title.get_text().replace(" | APPro ERP da BraVo", " | APPro ERP"))
        if m: og("og:description", m["content"])
        og("og:url", f"{SITE_URL}/pt/{fn}")
        og("og:locale", "pt_BR"); og("og:locale:alternate", "es_LA")
        og("og:image", f"{SITE_URL}/img/og-pt.jpg")
        og("og:image:alt", "APPro ERP: gestão inteligente para centros de serviço automotivo")
        nav = soup.find("nav", class_="idioma")
        if nav: nav["aria-label"] = "Idioma"
    if fn == "soluciones.html":
        blk = soup.find(id="por-tipo")
        if blk: blk.decompose()
    # asset paths
    for el in soup.find_all(True):
        for a in ("src", "href", "poster"):
            v = el.get(a)
            if v and re.match(r"(css|js|img)/", v): el[a] = "../" + v
    # selector
    nav = soup.find("nav", class_="idioma")
    if nav:
        span, link = nav.find("span"), nav.find("a")
        flag_es, flag_br = span.svg, link.svg
        new = BeautifulSoup(f'<a href="../{fn}" hreflang="es" lang="es" aria-label="Español" title="Español"></a><span aria-current="true" aria-label="Português" title="Português"></span>', "html.parser")
        a_es, s_br = new.find("a"), new.find("span")
        a_es.append(flag_es.extract()); s_br.append(flag_br.extract())
        nav.clear(); nav.append(a_es); nav.append(s_br)
    # precios: Brasil by default
    if fn == "precios.html":
        # PT: solo Brasil, sin selector de región
        for p_ in soup.find_all(attrs={"role": "tabpanel"}):
            if p_.get("data-panel") != "br": p_.decompose()
        tl = soup.find(attrs={"role": "tablist"})
        if tl: tl.parent.decompose()
        for b in soup.find_all(attrs={"role": "tab"}):
            b["aria-selected"] = "true" if b.get("data-tab") == "br" else "false"
        for p in soup.find_all(attrs={"role": "tabpanel"}):
            if p.get("data-panel") == "br": p.attrs.pop("hidden", None)
            else: p["hidden"] = ""
    # videos con versión en portugués (YouTube)
    VIDEO_PT = {"ItEV2EPsJEM": ("fuZ2jPC0eP0", "APPro ERP em ação")}
    for b in soup.find_all(attrs={"data-yt": True}):
        if b["data-yt"] in VIDEO_PT:
            b["data-yt"], b["data-titulo"] = VIDEO_PT[b["data-yt"]]
            b["aria-label"] = "Reproduzir vídeo: " + b["data-titulo"]
    # hreflang alternates
    head = soup.head
    for code, href in (("es", f"../{fn}"), ("pt-BR", fn)):
        l = soup.new_tag("link", rel="alternate", hreflang=code, href=href); head.append(l)
    open(PT + fn, "w").write(str(soup))
print("pages", len(glob.glob(PT + "*.html")), "translations", len(M))
json.dump(sorted(missing), open("/tmp/missing.json", "w"), ensure_ascii=False, indent=0)
print("untranslated", len(missing))
