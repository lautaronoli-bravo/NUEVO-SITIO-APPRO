import html as _h
import os, re, struct, urllib.parse
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Imágenes y videos copiados del WordPress anterior (antes en autopartespro.com/wp-content/uploads/)
WP = "img/wp/uploads/"
LOGO = WP + "2026/11/image-2.webp"  # isotipo APPro ERP: ícono de la pestaña y mockups
LOGO_ERP = "img/logo-appro-erp.svg"  # logo APPro ERP para fondo claro
LOGO_ERP_B = "img/logo-appro-erp-blanco.svg"  # para fondo oscuro
WA = "https://wa.me/5491141889097"
PLAY = "https://play.google.com/store/apps/details?id=com.bravo.appro_app"
PLAY_ICO = '<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path fill="currentColor" d=\"M22.018 13.298l-3.919 2.218-3.515-3.493 3.543-3.521 3.891 2.202a1.49 1.49 0 0 1 0 2.594zM1.337.924a1.486 1.486 0 0 0-.112.568v21.017c0 .217.045.419.124.6l11.155-11.087L1.337.924zm12.207 10.065l3.258-3.238L3.45.195a1.466 1.466 0 0 0-.946-.179l11.04 10.973zm0 2.067l-11 10.933c.298.036.612-.016.906-.183l13.324-7.54-3.23-3.21z\"/></svg>'
def collage(escritorio, celular, etiqueta):
    """Collage animado: ventana de escritorio y celular que van pasando capturas (CSS, sin JS)."""
    def capas(items, clase):
        n = len(items)
        return "".join(f'<div class="cl-capa" style="--i:{k};--n:{n}">{img(src, alt)}</div>' for k, (src, alt) in enumerate(items))
    return (f'<div class="collage" role="img" aria-label="{etiqueta}">'
            f'<div class="cl-pc"><div class="cl-barra"><i></i><i></i><i></i></div><div class="cl-pantalla">{capas(escritorio, "pc")}</div></div>'
            f'<div class="cl-cel"><div class="cl-pantalla">{capas(celular, "cel")}</div></div>'
            '<span class="cl-chip cl-chip-1">Órdenes en tiempo real</span><span class="cl-chip cl-chip-2">App para el técnico</span></div>')

def play_badge(nota=True):
    """Botón Google Play y aclaración de que la app es para clientes con plan."""
    b = f'<a class="badge-play" href="{PLAY}" target="_blank" rel="noopener">{PLAY_ICO}<span><small>Disponible en</small>Google Play</span></a>'
    if nota:
        b += '<p class="nota-app">Exclusiva para clientes de APPro ERP con cualquiera de los planes activos. Ingresás con tu usuario del sistema.</p>'
    return b
DEMO = "solicitud-de-demo.html"
CAL = "https://calendly.com/mariela-bravosm"
SISTEMA = "https://approcrm.com/"
FLAG_ES = '<svg viewBox="0 0 30 20" width="26" height="18" aria-hidden="true"><rect width="30" height="20" rx="3" fill="#C60B1E"/><rect y="5" width="30" height="10" fill="#FFC400"/></svg>'
FLAG_AR = '<svg viewBox="0 0 30 20" width="26" height="18" aria-hidden="true"><rect width="30" height="20" rx="3" fill="#74ACDF"/><rect y="6.67" width="30" height="6.66" fill="#fff"/><circle cx="15" cy="10" r="2" fill="#F6B40E"/></svg>'
FLAG_CR = '<svg viewBox="0 0 30 20" width="26" height="18" aria-hidden="true"><rect width="30" height="20" rx="3" fill="#002B7F"/><rect y="3.33" width="30" height="13.34" fill="#fff"/><rect y="6.67" width="30" height="6.66" fill="#CE1126"/></svg>'
FLAG_BO = '<svg viewBox="0 0 30 20" width="26" height="18" aria-hidden="true"><rect width="30" height="20" rx="3" fill="#007934"/><path d="M3 0h24a3 3 0 0 1 3 3v3.67H0V3a3 3 0 0 1 3-3z" fill="#D52B1E"/><rect y="6.67" width="30" height="6.66" fill="#F9E300"/></svg>'
FLAG_MX = '<svg viewBox="0 0 30 20" width="26" height="18" aria-hidden="true"><rect width="30" height="20" rx="3" fill="#fff"/><path d="M3 0h7v20H3a3 3 0 0 1-3-3V3a3 3 0 0 1 3-3z" fill="#006847"/><path d="M20 0h7a3 3 0 0 1 3 3v14a3 3 0 0 1-3 3h-7z" fill="#CE1126"/><circle cx="15" cy="10" r="2.2" fill="#8C6B3E"/></svg>'
FLAG_BR = '<svg viewBox="0 0 30 20" width="26" height="18" aria-hidden="true"><rect width="30" height="20" rx="3" fill="#009B3A"/><path d="M15 2.6 27 10 15 17.4 3 10z" fill="#FEDF00"/><circle cx="15" cy="10" r="4.6" fill="#002776"/><path d="M10.6 9.2c2.9-.5 6.1.1 8.8 1.6" stroke="#fff" stroke-width=".9" fill="none"/></svg>'
RUEDA = '<svg class="rueda" viewBox="0 0 600 600" aria-hidden="true" fill="none" stroke="{c}"><circle cx="300" cy="300" r="270" stroke-width="54" stroke-dasharray="20 9"></circle><circle cx="300" cy="300" r="222" stroke-width="26" stroke-dasharray="46 7"></circle><circle cx="300" cy="300" r="196" stroke-width="10" stroke-dasharray="12 12"></circle><circle cx="300" cy="300" r="150" stroke-width="3"></circle><circle cx="300" cy="300" r="104" stroke-width="22" stroke-dasharray="54 28"></circle></svg>'

BOXES = "https://bravodigitalsolutions.net/bravo-boxes.html"
# (enlace, nombre, descripción, tipo): "erp" = producto principal, "fn" = función de APPro ERP, "ext" = producto aparte (pestaña nueva)
SOL = [("appro-erp.html", "APPro ERP", "Sistema integral para el posventa", "erp"),
       ("cotizaciones-y-ordenes.html", "Cotizaciones y órdenes", "Opciones, formas de pago y WhatsApp", "fn"),
       ("facturacion-y-cuentas-corrientes.html", "Facturación y cuentas corrientes", "Cobranzas, pagos y tesorería", "fn"),
       ("stock-e-inventario.html", "Stock e inventario", "Por sucursal y depósito, con compras con IA", "fn"),
       ("turnos-recordatorios-y-reportes.html", "Turnos, recordatorios y reportes", "Agenda, avisos e indicadores", "fn"),
       ("appro.html", "CRM, marketing y fidelización BMP", "Clientes, campañas, WhatsApp y retorno", "fn"),
       ("checklist.html", "Checklist digital", "Inspección con fotos e IA", "fn"),
       ("sophia.html", "SophIA", "La inteligencia artificial del taller", "fn"),
       (BOXES, "BraVo Boxes", "Producto aparte: datos convertidos en decisiones", "ext")]
NAV = [("precios.html", "Precios"), ("casos-de-exito.html", "Casos de éxito"), ("quienes-somos.html", "Quiénes somos"), ("partner.html", "Partner"), ("blog.html", "Blog")]
TIPOS = [("software-para-talleres-mecanicos.html", "Talleres mecánicos", "Órdenes, checklist y repuestos"),
         ("software-para-gomerias.html", "Gomerías", "Neumáticos, stock y scanner"),
         ("software-para-lubricentros.html", "Lubricentros", "Servicios rápidos y recordatorios"),
         ("software-para-redes-de-servicio.html", "Redes multisucursal", "Todas las sucursales en una pantalla"),
         ("software-para-concesionarias.html", "Concesionarias", "Posventa y fidelización")]
RECURSOS = [("casos-de-exito.html", "Casos de éxito y testimonios", "Resultados y opiniones de centros que usan APPro ERP"),
            ("blog.html", "Blog", "Novedades y buenas prácticas"),
            ("quienes-somos.html", "Quiénes somos", "BraVo Digital Solutions"),
            ("partner.html", "Partner", "Sumate como socio comercial")]


def wp(p):
    return p if p.startswith(("http", "img/")) else WP + p


def esc(t):
    return _h.escape(t, quote=False)


SIN_BARRA = {"solicitud-de-demo.html", "gracias.html", "login.html"}
WA_ICO = '<svg viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.8-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>'


def header(active):
    sol_act = active in [x[0] for x in SOL]
    def _it(h, t, d, k):
        ext = ' target="_blank" rel="noopener"' if k == "ext" else ""
        cur = ' aria-current="page"' if h == active else ""
        return f'<a class="sub-{k}" href="{h}"{ext}{cur}>{t}{" ↗" if k == "ext" else ""}<small>{d}</small></a>'
    sub = (_it(*SOL[0]) + '<p class="sub-rotulo">Funciones de APPro ERP</p>'
           + "".join(_it(*x) for x in SOL if x[3] == "fn") + "".join(_it(*x) for x in SOL if x[3] == "ext"))
    def _menu(titulo, items, rotulo=None):
        act = ' class="activo"' if active in [x[0] for x in items] else ""
        cuerpo = "".join(_it(h, t, d, "fn") for h, t, d in items)
        return f'<details class="sub"><summary{act}>{titulo}</summary><div class="sub-panel sub-con-desc">{cuerpo}</div></details>'
    nav = (f'<a href="precios.html"{" aria-current=\"page\"" if active == "precios.html" else ""}>Precios</a>'
           + _menu("Recursos", RECURSOS))
    return f'''<a class="salto" href="#contenido">Ir al contenido</a>
<header class="cab"><div class="wrap">
<a class="logo" href="index.html" aria-label="APPro ERP, inicio"><img class="logo-claro" src="{LOGO_ERP}" alt="APPro ERP" width="108" height="44"><img class="logo-oscuro" src="{LOGO_ERP_B}" alt="" width="108" height="44" style="display:none"></a>
{'' if active in SIN_BARRA else f'<a class="btn btn-rojo cab-demo" href="{DEMO}">Demo</a>'}
<input type="checkbox" id="nav" class="nav-toggle" aria-label="Abrir menú">
<label for="nav" class="burger" aria-hidden="true"><svg class="ico-abrir" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg><svg class="ico-cerrar" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></label>
<nav class="menu" aria-label="Principal">
<details class="sub"><summary{' class="activo"' if sol_act else ''}>Producto</summary><div class="sub-panel">{sub}</div></details>
{nav}
<a class="btn btn-sistema" href="{SISTEMA}" target="_blank" rel="noopener">Ingresar a APPro ERP <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg></a>
<a class="btn btn-rojo btn-demo" href="{DEMO}">Solicitá una demo</a>
</nav>
<button type="button" class="tema" aria-label="Modo oscuro" aria-pressed="false" title="Modo oscuro"><svg class="luna" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg><svg class="sol" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>
<nav class="idioma" aria-label="Idioma"><span aria-current="true" aria-label="Español" title="Español">{FLAG_ES}</span><a href="{'pt/index.html' if active == 'politica-de-privacidad.html' else 'pt/' + active}" hreflang="pt-BR" lang="pt-BR" aria-label="Português" title="Português">{FLAG_BR}</a></nav>
<a class="cab-sistema" href="{SISTEMA}" target="_blank" rel="noopener">Ingresar a APPro ERP <span aria-hidden="true">↗</span></a>
</div></header>'''


# Partner de implementación en México. Logo reconstruido (ícono SVG + texto); reemplazar por el archivo original cuando llegue.
AVG_LOGO = ('<span class="avg-logo" role="img" aria-label="Avanguardia Tech">'
            '<svg viewBox="0 0 40 32" width="40" height="32" aria-hidden="true"><path d="M7 5 L20 16 L7 27 Z" fill="none" stroke="#F2C14E" stroke-width="5" stroke-linejoin="round"/>'
            '<path d="M33 5 L20 16 L33 27 Z" fill="none" stroke="#4A6CD4" stroke-width="5" stroke-linejoin="round"/><path d="M16 12.6 L24 19.4" stroke="#C9D3F2" stroke-width="5" stroke-linecap="round"/></svg>'
            '<span class="avg-txt"><b>Avanguardia Tech</b><small>Great solutions, happy customers</small></span></span>')
AVG_TEXTO = "Empresa con amplia trayectoria en México en temas fiscales y contables, con años de experiencia respaldando a empresas. Se encarga de la implementación de APPro ERP en México y te acompaña en lo fiscal y contable."
# Partner de implementación en Brasil: logo descargado de itbrasil.com.br; texto con datos de su sitio (15 años, ERP y Odoo).
ITB_LOGO = '<img class="itb-logo" src="img/socios/it-brasil.png" alt="IT Brasil Soluções Corporativas" width="455" height="120" loading="lazy">'
ITB_TEXTO = "Empresa brasileña con 15 años de historia en soluciones corporativas, ERP y Odoo, con metodología propia de implementación. Se encarga de la implementación de APPro ERP en Brasil y te acompaña en el día a día."
# Partner comercial y de consultoría en Brasil: logos de siga2r.com.br (claro y blanco); texto con datos de su sitio.
SIGA_LOGO = ('<span class="siga-logo"><img class="solo-claro" src="img/socios/siga2r.png" alt="SIGA 2R" width="394" height="93" loading="lazy">'
             '<img class="solo-oscuro" src="img/socios/siga2r-blanco.png" alt="" width="394" height="93" loading="lazy"></span>')
SIGA_TEXTO = "Consultora especializada en empresas familiares y pymes del sector automotor: sistema de gestión y CRM, capacitación operativa, mentoría, gobernanza y sucesión empresarial. Representa a APPro ERP en Brasil."
PARTNERS = {"mx": [(AVG_LOGO, "Partner de implementación en México", AVG_TEXTO)],
            "br": [(ITB_LOGO, "Partner de implementación en Brasil", ITB_TEXTO), (SIGA_LOGO, "Partner comercial y de consultoría en Brasil", SIGA_TEXTO)]}
def partner(pais, solo=False):
    attr = f' data-solo-pais="{pais}"' if solo else ''
    html = "".join(f'<div class="avg-partner"{attr}>{logo}<div><p class="rotulo">{rot}</p><p>{txt}</p><p class="avg-nota">Partner no exclusivo.</p></div></div>' for logo, rot, txt in PARTNERS[pais])
    # Tarjetas chicas en una fila (Brasil: dos; México: una, del mismo tamaño)
    return f'<div class="partners-fila"{attr}>{html}</div>'
def avg_partner(solo_mx=False):
    return partner("mx", solo_mx)


# Asociaciones del sector de las que APPro ERP es miembro (pie y nota del blog).
ASOCIACIONES = [("UCON", "Argentina", "https://ucon.com.ar", "img/socios/ucon.png"),
                ("ANDELLAC", "México", "https://andellac.com.mx", "img/socios/andellac.png"),
                ("ASSOBAN", "Brasil", "https://assoban.com.br", "img/socios/assoban.png")]
def asociaciones(cls="asoc"):
    return f'<div class="{cls}">' + "".join(f'<a href="{u}" target="_blank" rel="noopener" title="{n} · {pais}">{img(src, n + " · " + pais)}</a>' for n, pais, u, src in ASOCIACIONES) + '</div>'

def footer():
    col = lambda t, ls: f'<div><h4>{t}</h4>' + "".join(f'<a href="{h}"' + (' target="_blank" rel="noopener"' if h == BOXES else ' data-cookies' if h == "#cookies" else "") + f'>{x}</a>' for h, x in ls) + '</div>'
    return f'''<section class="cierre">{RUEDA.format(c="#fff")}<div class="wrap"><div><h2 class="display">Solicitá una demo</h2><p>Todo lo que necesita un centro de servicios, en un solo lugar. Con el respaldo de BraVo.</p></div>
<div class="botones"><a class="btn btn-blanco" href="{DEMO}">Solicitá una demo</a><a class="btn btn-linea-blanca" href="{WA}">Consultá por WhatsApp</a></div></div></section>
<footer class="pie"><div class="wrap">
<div class="pie-cols">
<div><img src="{LOGO_ERP_B}" alt="APPro ERP" width="128" height="52" style="margin-bottom:14px"><p>Software de centros de servicio automotriz. Con el respaldo de BraVo Digital Solutions.</p><a href="mailto:contact@bravosm.com" style="margin-top:10px;font-weight:700">contact@bravosm.com</a></div>
{col("Soluciones", [(h, t) for h, t, d, k in SOL] + [("soluciones.html", "Todas las soluciones")])}
{col("Empresa", NAV)}
{col("Clientes", [(SISTEMA, "Ingresar a APPro ERP"), (DEMO, "Solicitud de demo"), (WA, "WhatsApp")])}
{col("Legales", [("aviso-legal.html", "Aviso legal"), ("descargo-de-responsabilidad.html", "Descargo de responsabilidad"), ("politica-de-privacidad.html", "Política de privacidad"), ("privacidad-ue.html", "Privacidad (UE)"), ("privacidad-uk.html", "Privacidad (UK)"), ("privacidad-br.html", "Privacidad (BR)"), ("cookies-ue.html", "Cookies (UE)"), ("cookies-uk.html", "Cookies (UK)"), ("cookies-br.html", "Cookies (BR)"), ("#cookies", "Configurar cookies")])}
</div>
<div class="pie-asoc"><p class="rotulo">Miembro de</p>{asociaciones()}</div>
<div class="pie-base"><span>Software de centros de servicio automotriz · © 2026 APPro Soluciones Digitales.<span class="pie-avg" data-solo-pais="mx"> Partner de implementación en México (no exclusivo): Avanguardia Tech.</span><span class="pie-avg" data-solo-pais="br"> Partners en Brasil (no exclusivos): IT Brasil (implementación) y SIGA 2R (comercial y consultoría).</span></span><label class="pie-pais">País <select data-pais-sel aria-label="Tu país"><option value="ar">Argentina</option><option value="mx">México</option><option value="br">Brasil</option><option value="latam">Otro país</option></select></label><span><a href="https://www.facebook.com/autopartesproCRM" style="display:inline">Facebook</a> · <a href="https://www.instagram.com/autopartespro/" style="display:inline">Instagram</a></span></div>
</div></footer>
<a class="wa" href="{WA}" aria-label="Escribinos por WhatsApp">{WA_ICO}</a>'''


from seo import NOINDEX as _NOINDEX
SCHEMA_JSON = (
    '{"@context":"https://schema.org","@graph":['
    '{"@type":"Organization","@id":"https://approerp.com/#org","name":"APPro ERP",'
    '"alternateName":"APPro ERP de BraVo","url":"https://approerp.com/",'
    '"parentOrganization":{"@type":"Organization","name":"BraVo Digital Solutions"}},'
    '{"@type":"WebSite","@id":"https://approerp.com/#website","name":"APPro ERP",'
    '"url":"https://approerp.com/","inLanguage":"es","publisher":{"@id":"https://approerp.com/#org"}}]}'
)


TEMA_INIT = """<script>document.documentElement.classList.add("js");(function(){var t=null;try{t=localStorage.getItem("appro-tema")}catch(e){}if(!t){t=window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light"}if(t==="dark")document.documentElement.setAttribute("data-theme","dark")})();</script>
"""
TEMA_JS = """<script>(function(){var b=document.querySelector(".tema");if(!b)return;
function pinta(){b.setAttribute("aria-pressed",document.documentElement.getAttribute("data-theme")==="dark"?"true":"false")}
pinta();b.addEventListener("click",function(){var oscuro=document.documentElement.getAttribute("data-theme")!=="dark";
if(oscuro)document.documentElement.setAttribute("data-theme","dark");else document.documentElement.removeAttribute("data-theme");
try{localStorage.setItem("appro-tema",oscuro?"dark":"light")}catch(e){}pinta()})})();</script>"""
# Dirección pública del sitio para las tarjetas al compartir (og:url, og:image). Dominio principal: approerp.com;
# autopartespro.com (histórico) y approerp.com.br redirigen a él (ver GUIA-DNS-VERCEL.md y vercel.json).
SITE_URL = "https://approerp.com"


def page(fn, title, body, desc="APPro ERP de BraVo · CRM automotriz para centros de servicio.", lang="es", script=""):
    ROBOTS_TAG = '<meta name="robots" content="noindex,follow">' if fn in _NOINDEX else ""
    DEMO_FLOT = ''  # sin botón de demo flotante ni barra fija: el WhatsApp flotante (.wa) queda en todas las pantallas
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} | APPro ERP de BraVo</title>
<meta name="description" content="{_h.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="APPro ERP">
<meta property="og:title" content="{esc(title)} | APPro ERP">
<meta property="og:description" content="{_h.escape(desc)}">
<meta property="og:url" content="{SITE_URL}/{fn}">
<meta property="og:locale" content="es_LA">
<meta property="og:locale:alternate" content="pt_BR">
<meta property="og:image" content="{SITE_URL}/img/og-es.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="APPro ERP: gestión inteligente para centros de servicio automotriz">
<meta name="twitter:card" content="summary_large_image">
<meta name="facebook-domain-verification" content="ccw8uf46ivhcpwacg3or64ohvekm71">
{ROBOTS_TAG}<script type="application/ld+json">{SCHEMA_JSON}</script>
<link rel="icon" href="{LOGO}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,600;0,700;1,700;1,800&amp;family=Manrope:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet">
{TEMA_INIT}<link rel="stylesheet" href="css/site.css?v={_v("site.css")}">
<link rel="stylesheet" href="css/motion.css?v={_v("motion.css")}">
<script>document.documentElement.classList.add("m");setTimeout(function(){{if(!window.__motion)document.documentElement.classList.add("m-ready")}},2500)</script>
<script src="js/motion.js?v={_v("motion.js")}" defer></script>
<script src="js/ui.js?v={_v("ui.js")}" defer></script>
<script src="js/pais.js?v={_v("pais.js")}" defer></script>
<script src="js/tracking.js?v={_v("tracking.js")}" defer></script>
</head>
<body>
{header(fn)}
<main id="contenido">
{body}
</main>
{footer()}
{DEMO_FLOT}
{TEMA_JS}
{script}
</body>
</html>
'''


# ---------- componentes ----------
LARGA = 170  # caracteres: a partir de acá, en mobile la bajada del hero se corta a 3 líneas con "Leer más"

def hero(rotulo, h1, bajada, botones="", media="", solo=False, extra=""):
    cls = "hero solo" if (solo or not media) else "hero"
    media = media.replace('loading="lazy"', 'loading="eager" fetchpriority="high"', 1)
    m = f'<div class="hero-media">{media}</div>' if media else ""
    larga = len(_h.unescape(re.sub(r"<[^>]+>", "", bajada))) > LARGA
    baj = (f'<p class="bajada larga" id="hero-bajada">{bajada}</p><button type="button" class="leer-mas" aria-expanded="false" aria-controls="hero-bajada"><span class="lm-mas">Leer más</span><span class="lm-menos">Leer menos</span></button>'
           if larga else f'<p class="bajada">{bajada}</p>')
    return f'<section class="{cls}">{RUEDA.format(c="#002B49")}<div class="wrap"><div>{f'<p class="rotulo">{rotulo}</p>' if rotulo else ''}<h1{' style="margin-top:14px"' if rotulo else ''}>{h1}</h1>{baj}{extra}{f"<div class=botones>{botones}</div>" if botones else ""}</div>{m}</div></section>'


def sec(inner, cls="", id_=None):
    i = f' id="{id_}"' if id_ else ""
    return f'<section class="sec {cls}"{i}><div class="wrap">{inner}</div></section>'


def titulo(rot, h2, baj="", centro=False):
    return f'<div class="titulo{" centro" if centro else ""}">' + (f'<p class="rotulo">{rot}</p>' if rot else "") + f'<h2 class="display">{h2}</h2>' + (f'<p class="bajada">{baj}</p>' if baj else "") + '</div>'


def btn(t, href, k="rojo"):
    return f'<a class="btn btn-{k}" href="{href}">{t}</a>'


def botones(*b):
    return '<div class="botones">' + "".join(b) + '</div>'


def _medidas(path):
    """Ancho y alto de una imagen local (PNG, JPG, GIF o WebP), sin dependencias externas."""
    try:
        with open(urllib.parse.unquote(path), "rb") as f:
            d = f.read(1 << 20)
    except OSError:
        return None
    if d[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", d[16:24])
    if d[:6] in (b"GIF87a", b"GIF89a"):
        return struct.unpack("<HH", d[6:10])
    if d[:4] == b"RIFF" and d[8:12] == b"WEBP":
        k = d[12:16]
        if k == b"VP8 ":
            w, h = struct.unpack("<HH", d[26:30]); return w & 0x3FFF, h & 0x3FFF
        if k == b"VP8L":
            b = int.from_bytes(d[21:25], "little"); return (b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1
        if k == b"VP8X":
            return int.from_bytes(d[24:27], "little") + 1, int.from_bytes(d[27:30], "little") + 1
    if d[:2] == b"\xff\xd8":
        i = 2
        while i < len(d) - 9:
            if d[i] != 0xFF:
                i += 1; continue
            mk = d[i + 1]
            if mk in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", d[i + 5:i + 9]); return w, h
            i += 2 + struct.unpack(">H", d[i + 2:i + 4])[0]
    return None


def img(src, alt="", cls="", style=""):
    c = f' class="{cls}"' if cls else ""
    s = f' style="{style}"' if style else ""
    u = wp(src)
    wh = _medidas(os.path.join(RAIZ, u)) if u.startswith("img/") else None
    d = f' width="{wh[0]}" height="{wh[1]}"' if wh else ""
    return f'<img src="{u}" alt="{_h.escape(alt)}"{d} loading="lazy"{c}{s}>'


def grilla(items, cls=""):
    return f'<div class="grilla {cls}">' + "".join(items) + '</div>'


def card(title, text="", image=None, contain=False, extra="", cls=""):
    im = img(image, title, "cimg contain" if contain else "cimg") if image else ""
    return f'<div class="card {cls}">{im}<h3>{title}</h3>' + (f'<p>{text}</p>' if text else "") + extra + '</div>'


def card_num(n, title, text, oscura=False):
    return f'<div class="card num{" oscura" if oscura else ""}"><b>{n}</b><div><h3>{title}</h3><p>{text}</p></div></div>'


def linea(title, text=""):
    return f'<div class="linea-top"><h3>{title}</h3>' + (f'<p>{text}</p>' if text else "") + '</div>'


def checks(items):
    return '<ul class="lista-check">' + "".join(f"<li><span>{x}</span></li>" if "<a " in x else f"<li>{x}</li>" for x in items) + '</ul>'


def stat(n, label):
    return f'<div class="stat"><b>{n}</b><span>{label}</span></div>'


def dos(a, b, inv=False):
    return f'<div class="dos{" inv" if inv else ""}"><div>{a}</div><div>{b}</div></div>'


def yt(vid, title="Video"):
    return f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{_h.escape(title)}" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>'


def yt_portada(vid, title, imagen, alt):
    """Imagen con botón de play; el reproductor de YouTube se carga recién al hacer clic."""
    return (f'<button type="button" class="yt-portada" data-yt="{vid}" data-titulo="{_h.escape(title)}" aria-label="Reproducir video: {_h.escape(title)}">'
            f'{img(imagen, alt)}</button>')


def mp4(src, poster=None):
    return f'<div class="video"><video src="{wp(src)}" controls preload="metadata" playsinline></video></div>'


def filas(items):
    ic = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3"/></svg>'
    return '<div class="filas">' + "".join(f'<div>{ic}<div><h3>{t}</h3><p>{d}</p></div></div>' for t, d in items) + '</div>'


def faq(items):
    return '<div class="faq">' + "".join(f'<div><h3>{q}</h3><p>{a}</p></div>' for q, a in items) + '</div>'


def field(label, kind="text", req=True, ph="", options=None):
    s = " *" if req else ""
    r = " required" if req else ""
    if kind == "select":
        opts = options or ["Argentina", "México", "Brasil", "Chile", "Uruguay", "Paraguay", "Perú", "Colombia", "Ecuador", "Bolivia", "Costa Rica", "Panamá", "Otro"]
        c = f'<select{r}><option value="">Seleccioná una opción</option>' + "".join(f"<option>{o}</option>" for o in opts) + '</select>'
    elif kind == "textarea":
        c = f'<textarea{r}></textarea>'
    else:
        c = f'<input type="{kind}" placeholder="{ph}"{r}>'
    return f'<label>{label}{s}{c}</label>'


def _v(nombre):
    """Versión corta según el contenido: el navegador baja el CSS/JS nuevo en cada publicación con cambios."""
    import hashlib
    return hashlib.sha1(open(os.path.join(RAIZ, "_generador", nombre), "rb").read()).hexdigest()[:8]


def contacto(title, sub, cal="Agendá una reunión"):
    """Reemplaza a los formularios: agendar por Calendly y/o escribir por WhatsApp (no se pierden contactos)."""
    b = (btn(cal, CAL) if cal else "") + f'<a class="btn btn-wa" href="{WA}">{WA_ICO}<span>Escribinos por WhatsApp</span></a>'
    return (f'<div class="form contacto"><h3 class="cond" style="font-style:italic;font-weight:800;font-size:2rem">{title}</h3>'
            + (f'<p class="peque">{sub}</p>' if sub else "") + f'<div class="botones">{b}</div>'
            + '<p class="nota">También podés escribirnos a <a href="mailto:autopartespro@bravosm.com">autopartespro@bravosm.com</a>.</p></div>')


def form(title, sub, fields, boton, nota="Usamos tus datos para contactarte sobre APPro ERP. Podés darte de baja cuando quieras. <a href=\"privacidad-ue.html\">Política de privacidad</a>."):
    return f'<form class="form" onsubmit="return false"><h3 class="cond" style="font-style:italic;font-weight:800;font-size:2rem">{title}</h3>' + (f'<p class="peque">{sub}</p>' if sub else "") + "".join(fields) + f'<button class="btn btn-rojo" type="submit">{boton}</button><p class="nota">{nota}</p></form>'


def markup(text):
    """Convierte el marcado simple (# h2, ## h3, - lista, > cta) a HTML."""
    out, ul = [], []
    def flush():
        if ul:
            out.append("<ul>" + "".join(f"<li>{esc(x)}</li>" for x in ul) + "</ul>")
            ul.clear()
    for ln in text.split("\n"):
        ln = ln.rstrip()
        if not ln:
            continue
        if ln.startswith("- "):
            ul.append(ln[2:]); continue
        flush()
        if ln.startswith("## "):
            out.append(f"<h3>{esc(ln[3:])}</h3>")
        elif ln.startswith("# "):
            out.append(f"<h2>{esc(ln[2:])}</h2>")
        elif ln.startswith("!"):  # imagen: "!img/ruta.jpg|texto alternativo"
            src, _, alt = ln[1:].partition("|")
            out.append(f'<figure class="nota-img">{img(src.strip(), alt.strip())}</figure>')
        elif ln.startswith("> "):
            out.append(f'<p class="cta-linea">{esc(ln[2:])}</p>')
        else:
            out.append(f"<p>{esc(ln)}</p>")
    flush()
    return "\n".join(out)


# Reel de Instagram de APPro Brasil. tracking.js lo inserta solo con consentimiento de Marketing;
# sin consentimiento queda esta tarjeta. Instagram no permite que el video arranque solo.
IG_APPRO_BR = "https://www.instagram.com/reel/DW9vYP0j8rg/"
IG_LTE = "https://www.instagram.com/reel/DcBpUi-iMFd/"
LTE = "https://www.latintyreautopartsexpo.com/"
IG_UCON = "https://www.instagram.com/p/DfVKKw_HIIb/"
LI_EXPOBOR = "urn:li:activity:7475888212511703040"
EXPOBOR = "https://expobor.com.br/"
IG_EXPOBOR_SIGA = "https://www.instagram.com/reel/DaEY3EZooQv/"
IG_SPIRIT = "https://www.instagram.com/reel/DdcPVBnCYDI/"
SPIRIT = "https://www.spiritshop.com.br/"
def ig_reel(url=IG_APPRO_BR):
    return (f'<div class="ig-reel" data-ig="{url}"><div class="ig-aviso">'
            '<p>Video de Instagram. Para verlo acá, aceptá las cookies de Marketing.</p>'
            f'<div class="botones"><a class="btn btn-linea" href="{url}" target="_blank" rel="noopener">Ver en Instagram</a>'
            '<button class="btn btn-linea" type="button" data-cookies>Configurar cookies</button></div></div></div>')

# Medidas del post de Expobor en LinkedIn, tomadas del iframe real: "ancho:alto total:inicio del video" (px).
# tracking.js interpola con el ancho que le toca y muestra solo el video y las reacciones. Si LinkedIn cambia el post, volver a medir.
LI_MEDIDAS = {LI_EXPOBOR: "260:3151:2732,280:2924:2480,320:2614:2120,340:2513:1994,370:2390:1868,400:2260:1700,430:2150:1553,460:2146:1511,503:2074:1385,540:2099:1364,600:2048:1238"}

def li_post(urn):
    """Publicación de LinkedIn: tracking.js pone el iframe oficial solo con consentimiento de Marketing."""
    url = "https://www.linkedin.com/feed/update/" + urn
    med = f' data-medidas="{LI_MEDIDAS[urn]}"' if urn in LI_MEDIDAS else ""
    return (f'<div class="li-post" data-li="{urn}"{med}><div class="ig-aviso">'
            '<p>Video de LinkedIn. Para verlo acá, aceptá las cookies de Marketing.</p>'
            f'<div class="botones"><a class="btn btn-linea" href="{url}" target="_blank" rel="noopener">Ver en LinkedIn</a>'
            '<button class="btn btn-linea" type="button" data-cookies>Configurar cookies</button></div></div></div>')
