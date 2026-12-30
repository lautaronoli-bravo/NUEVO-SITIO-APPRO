import glob, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lib2 import SITE_URL
from seo import DESC_PT
from bs4 import BeautifulSoup, NavigableString, Comment
sys.path.insert(0, os.path.dirname(__file__))
from marcas import marcar, desmarcar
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
PT_DE = {"politica-de-privacidad.html": "privacidad-br.html"}  # español -> portugués cuando el nombre cambia
url_es = lambda f: SITE_URL + "/" + ("" if f == "index.html" else f)
url_pt = lambda f: SITE_URL + "/pt/" + f
missing = set()
for f in sorted(glob.glob(SITE + "*.html")):
    fn = os.path.basename(f)
    if fn in NO_PT: continue  # páginas nuevas sin traducción PT aún
    soup = BeautifulSoup(open(f).read(), "html.parser")
    desmarcar(soup)
    for _m in soup.find_all("meta", attrs={"name": "appro-pt"}): _m.decompose()  # solo para las páginas en español
    if True:
        soup.html["lang"] = "pt-BR"
        for _a in soup.find_all("a", href="politica-de-privacidad.html"): _a["href"] = "privacidad-br.html"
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
    VIDEO_PT = {"ItEV2EPsJEM": ("rSfmClJzA-4", "APPro ERP em ação")}
    for b in soup.find_all(attrs={"data-yt": True}):
        if b["data-yt"] in VIDEO_PT:
            b["data-yt"], b["data-titulo"] = VIDEO_PT[b["data-yt"]]
            b["aria-label"] = "Reproduzir vídeo: " + b["data-titulo"]
    # Contenido solo en español (clase solo-es): se saca en pt/.
    for c in soup.select(".solo-es"):
        c.decompose()
    # Contenido solo para Brasil (clase solo-pt, oculto en español): se muestra en pt/.
    for c in soup.select(".solo-pt"):
        c["class"] = [k for k in c["class"] if k != "solo-pt"]
    # Blog en portugués: los videos y varias imágenes están en español. Se sacan los videos y las imágenes
    # con texto o pantallas en español se cambian por portadas traducidas (img/blog-pt/) o se sacan.
    if fn.startswith("blog"):
        BLOG_IMG_PT = {
            "notas/pirelli-conecta.jpg": "pirelli-conecta.jpg",
            "notas/latin-tyre-expo.jpg": "latin-tyre-expo.jpg",
            "notas/asociaciones.jpg": "asociaciones.jpg",
            "notas/encuentro-neumatico.jpg": "encuentro-neumatico.jpg",
            "2026/04/portadas-blog-1.png": "chat-integrado.jpg",
            "2026/04/portadas-blog-2.png": "pesquisas-satisfacao.jpg",
            "2024/10/1726767546583-Portada-mailing-BRAVO-Perfit-750x350-1.png": "bmp-pesquisas.jpg",
            "2026/02/Diseno-sin-titulo-7.png": "novo-orcamento.jpg",
            "2026/02/Nuevo-pantalla-de-gestion-de-stock-2.png": "priorizacao-comercial.jpg",
            "2024/10/1722020432353-Portada-webinar-27-junio-13.png": "lembretes-produto.jpg",
            "2026/02/Nuevo-pantalla-de-gestion-de-stock.png": "gestao-estoque.jpg",
            "2025/05/nota-01-1.png": "marketing-ia.jpg",
        }
        BLOG_IMG_FUERA = ("2025/05/mockup.png", "2025/02/Captura-de-pantalla-2025-02-20-104816.png")
        for im in soup.find_all("img"):
            src = im.get("src", "")
            clave = next((k for k in BLOG_IMG_PT if src.endswith(k)), None)
            if clave:
                im["src"] = "../img/blog-pt/" + BLOG_IMG_PT[clave]; im["width"], im["height"] = "1200", "630"
                for a in ("srcset", "sizes"): im.attrs.pop(a, None)
            elif fn != "blog.html" and any(src.endswith(k) for k in BLOG_IMG_FUERA):
                im.decompose()
        if fn in ("blog-appro-erp-y-spiritshop.html", "blog-appro-erp-en-expobor.html"):  # nota solo para Brasil: se indexa en portugués
            for m in soup.find_all("meta", attrs={"name": "robots"}): m.decompose()
        if fn == "blog-novedades-appro-erp-brasil.html":  # nota solo para Brasil: se indexa en portugués y conserva su video
            for m in soup.find_all("meta", attrs={"name": "robots"}): m.decompose()
            # Reel de @appro_brasil debajo del video: tracking.js lo carga solo con consentimiento de Marketing.
            IG = "https://www.instagram.com/reel/DW9vYP0j8rg/"
            v = soup.select_one("article .video")
            if v is not None and not soup.select_one(".ig-reel"):
                bloque = BeautifulSoup(
                    '<h2>A APPro Brasil no Instagram</h2>'
                    f'<div class="ig-reel" data-ig="{IG}"><div class="ig-aviso">'
                    '<p>Vídeo do Instagram da APPro Brasil. Para vê-lo aqui, aceite os cookies de Marketing.</p>'
                    f'<div class="botones"><a class="btn btn-linea" href="{IG}" target="_blank" rel="noopener">Ver no Instagram</a>'
                    '<button class="btn btn-linea" type="button" data-cookies>Configurar cookies</button></div></div></div>', "html.parser")
                v.insert_after(bloque)
        elif fn != "blog.html":
            for v in soup.select("article .video"):
                prev = v.find_previous_sibling()
                if prev is not None and prev.name in ("h2", "h3") and prev.get_text(strip=True) in ("Veja como funciona",):
                    prev.decompose()
                v.decompose()
    # Casos de éxito en portugués: Rio Claro (Brasil) primero, con el fondo y el lado de la imagen alternados otra vez.
    if fn == "casos-de-exito.html":
        cs = soup.find_all("section", attrs={"data-caso": True})
        if cs:
            orden = [c for c in cs if c["data-caso"] == "rio-claro"] + [c for c in cs if c["data-caso"] != "rio-claro"]
            ancla = soup.new_tag("i"); cs[0].insert_before(ancla)
            for c in orden: ancla.insert_before(c.extract())
            ancla.decompose()
            for i, c in enumerate(orden):
                cl = [x for x in c["class"] if x != "gris"] + (["gris"] if i % 2 == 0 else [])
                c["class"] = cl
                d = c.find("div", class_="dos")
                d["class"] = [x for x in d["class"] if x != "inv"] + (["inv"] if i % 2 else [])
    # Tarjetas de casos del inicio: Rio Claro primero en portugués.
    # Precios Brasil: sin "inclui até 2 filiais" (pedido de Ricardo, dic. 2026); en español queda.
    for sp in soup.select(".erp-mas"):
        if "2 filiais" in sp.get_text() or "2 sucursales" in sp.get_text(): sp.decompose()
    for g in soup.select(".caso-cards .mq-grupo"):
        rc = g.find("a", attrs={"data-caso": "rio-claro"})
        if rc: g.insert(0, rc.extract())
    # Capturas del sistema en portugués (img/pt/, con la red y los datos de clientes tapados) en lugar de las capturas en español.
    CAP_PT = {"../img/app-home.jpg": "app-home.jpg", "../img/app-multimedia.jpg": "app-multimedia.jpg", "../img/app-nueva-orden.jpg": "app-nueva-orden.jpg", "../img/app-patente.jpg": "app-patente.jpg", "../img/app-ordenes.jpg": "app-ordenes.jpg", "../img/app-acciones.jpg": "app-acciones.jpg", "../img/app-firma.jpg": "app-firma.jpg", "../img/app-productos.jpg": "app-productos.jpg", "../img/app-checklist.jpg": "app-checklist.jpg", "../img/app-detalle.jpg": "app-detalle.jpg", "../img/areas-taller.jpg": "areas-taller.jpg", "../img/mayoristas.jpg": "mayoristas.jpg", "../img/red-talleres.jpg": "red-talleres.jpg", "../img/wp/uploads/2025/09/APPro-SEP25-Original.pptx.png": "ciclo-appro.png", "../img/wp/uploads/2025/08/INTELIGENCIA-ARTIFICIAL-4.png": "sophia-4.png", "../img/wp/uploads/2025/08/INTELIGENCIA-ARTIFICIAL-5.png": "sophia-5.png", "../img/wp/uploads/2025/08/INTELIGENCIA-ARTIFICIAL-6.png": "sophia-6.png", "../img/wp/uploads/2025/08/INTELIGENCIA-ARTIFICIAL-7.png": "sophia-7.png", "../img/wp/uploads/2025/08/INTELIGENCIA-ARTIFICIAL-8.png": "sophia-8.png", "../img/wp/uploads/2025/08/INTELIGENCIA-ARTIFICIAL-9.png": "sophia-9.png", "../img/erp-ordenes-zoom.jpg": "erp-ordens.jpg", "../img/tab-compras.jpg": "faturas.jpg", "../img/tab-cotizaciones.jpg": "cotacoes.jpg"}
    for im in soup.find_all("img"):
        if im.get("src") in CAP_PT:
            from PIL import Image as _I
            _orig = im["src"]
            n = "estoque.jpg" if (fn == "stock-e-inventario.html" and im["src"] == "../img/tab-compras.jpg") else CAP_PT[im["src"]]
            w, h = _I.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "img", "pt", n)).size
            im["src"] = "../img/pt/" + n; im["width"], im["height"] = str(w), str(h)
            ALT_CAP = {"../img/tab-cotizaciones.jpg": "Cotações no APPro ERP",}
            if _orig in ALT_CAP: im["alt"] = ALT_CAP[_orig]
            ALT_APP = {"app-ordenes.jpg": "App do APPro ERP: ordens de serviço", "app-acciones.jpg": "App do APPro ERP: ações da ordem, com checklist, escaneamento de pneus, assinatura e multimídia", "app-firma.jpg": "App do APPro ERP: assinatura de conformidade do cliente", "app-productos.jpg": "App do APPro ERP: nova ordem com cliente, veículo e serviços", "app-checklist.jpg": "Checklist do APPro ERP no app: alinhamento e balanceamento com OK, preventivo ou troca", "app-detalle.jpg": "App do APPro ERP: detalhes da ordem com veículo, cliente e ações"}
            ALT_APP.update({"app-home.jpg": "App do APPro ERP: início com ordens, catálogos, clientes e empresas", "app-multimedia.jpg": "App do APPro ERP: vídeos e áudios da ordem", "app-nueva-orden.jpg": "App do APPro ERP: nova ordem pela placa e pelo cliente", "app-patente.jpg": "App do APPro ERP: nova ordem pela placa e cadastro do veículo", "tablet-celular.png": "APPro ERP no tablet e no celular: checklist e controle de pneus. Reproduzir vídeo"})
            if n in ALT_APP: im["alt"] = ALT_APP[n]
            if n == "tablet-celular.png" and im.parent.name == "button": im.parent["class"] = im.parent.get("class", []) + ["con-play"]
            if n == "tablet-celular.png":
                hm = im.find_parent("div", class_="hero-media")
                if hm: hm["class"] = hm.get("class", []) + ["limpia"]
    # Inicio en portugués: la foto del taller lleva una bandera de Brasil en la pared.
    for im in soup.find_all("img", src="../img/hero-taller.jpg"):
        im["src"] = "../img/hero-taller-br.jpg"
    # Versión oficial en portugués: sin traductor del navegador (Google no ofrece traducirla).
    soup.html["translate"] = "no"
    for _m in soup.find_all("meta", attrs={"name": "google"}): _m.decompose()
    soup.head.append(soup.new_tag("meta", attrs={"name": "google", "content": "notranslate"}))
    # Palabras de Ricardo para la app de clientes y BraVo Boxes (femenino: "a BraVo Boxes").
    for _t in list(soup.find_all(string=re.compile(r"Mi Garage|BraVo Boxes"))):
        if _t.parent.name in ("script", "style"): continue
        _n = str(_t).replace("Mi Garage", "Meu Garage")
        _n = re.sub(r"\b(com|de|em|por|para) o BraVo Boxes", lambda m: {"com": "com a", "de": "da", "em": "na", "por": "pela", "para": "para a"}[m.group(1)] + " BraVo Boxes", _n)
        _n = re.sub(r"\b([Dd]o|[Nn]o|[Pp]elo|[Aa]o|O|o) BraVo Boxes", lambda m: {"do": "da", "Do": "Da", "no": "na", "No": "Na", "pelo": "pela", "Pelo": "Pela", "ao": "à", "Ao": "À", "o": "a", "O": "A"}[m.group(1)] + " BraVo Boxes", _n)
        if _n != str(_t): _t.replace_with(_n)
    # hreflang (direcciones completas): español, portugués de Brasil y x-default (español).
    head = soup.head
    for _l in head.find_all("link", rel="alternate", hreflang=True): _l.decompose()
    _es = {v: k for k, v in PT_DE.items()}.get(fn, fn)
    for code, href in (("es", url_es(_es)), ("pt-BR", url_pt(fn)), ("x-default", url_es(_es))):
        head.append(soup.new_tag("link", rel="alternate", hreflang=code, href=href))
    # Canonical de cada página en portugués: su propia dirección.
    for _c in head.find_all("link", rel="canonical"): _c.decompose()
    head.append(soup.new_tag("link", rel="canonical", href=url_pt(fn)))
    # Logo de Brasil ("ERP - BRASIL", mismo ancho que el logo de siempre) en todas las páginas en portugués.
    for _im in soup.find_all("img", src=re.compile(r"img/logo-appro-erp(-blanco)?\.svg$")):
        _im["src"] = _im["src"].replace("logo-appro-erp", "logo-appro-erp-brasil")
        if _im.get("alt"): _im["alt"] = "APPro ERP Brasil"
    # Enlaces al sitio de BraVo: su versión en portugués.
    BRAVO_PT = {"https://bravodigitalsolutions.net/bravo-boxes.html": "https://bravodigitalsolutions.net/pt/bravo-boxes.html",
                "https://bravodigitalsolutions.net/": "https://bravodigitalsolutions.net/pt/",
                "https://bravodigitalsolutions.net/appro-erp-y-apps.html": "https://bravodigitalsolutions.net/pt/appro-erp-e-apps.html"}
    for _a in soup.find_all("a", href=True):
        if _a["href"] in BRAVO_PT: _a["href"] = BRAVO_PT[_a["href"]]
    marcar(soup)
    # Las páginas noindex en español también van noindex en portugués (no entran al sitemap).
    from seo import NOINDEX as _NI
    if fn in _NI and not soup.find("meta", attrs={"name": "robots"}):
        soup.head.append(soup.new_tag("meta", attrs={"name": "robots", "content": "noindex,follow"}))
    open(PT + fn, "w").write(str(soup))

# Páginas en español: marcas sin traducir y, para el aviso "Este site está disponível em português" (pais.js),
# la dirección de su versión en portugués (o el inicio de /pt/ si no tiene).
for f in sorted(glob.glob(SITE + "*.html")):
    fn = os.path.basename(f)
    soup = BeautifulSoup(open(f).read(), "html.parser")
    marcar(soup)
    _pt = PT_DE.get(fn) or (fn if os.path.exists(PT + fn) else None)
    destino = "pt/" + (_pt or "index.html")
    for m in soup.find_all("meta", attrs={"name": "appro-pt"}): m.decompose()
    _attrs = {"name": "appro-pt", "content": destino}
    if _pt: _attrs["data-propia"] = ""  # pais.js redirige a Brasil solo si hay versión propia
    soup.head.append(soup.new_tag("meta", attrs=_attrs))
    for _l in soup.head.find_all("link", rel="alternate", hreflang=True): _l.decompose()
    if _pt:
        for code, href in (("es", url_es(fn)), ("pt-BR", url_pt(_pt)), ("x-default", url_es(fn))):
            soup.head.append(soup.new_tag("link", rel="alternate", hreflang=code, href=href))
    # Canonical de cada página en español: su propia dirección completa.
    for _c in soup.head.find_all("link", rel="canonical"): _c.decompose()
    soup.head.append(soup.new_tag("link", rel="canonical", href=url_es(fn)))
    open(f, "w").write(str(soup))
print("pages", len(glob.glob(PT + "*.html")), "translations", len(M))
json.dump(sorted(missing), open("/tmp/missing.json", "w"), ensure_ascii=False, indent=0)
print("untranslated", len(missing))
