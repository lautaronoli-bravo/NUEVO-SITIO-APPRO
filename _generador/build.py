import os, shutil, sys, re, glob
GEN = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, GEN)
import lib2
from pages_a import P as A
from pages_b import P as B
from pages_c import P as C
from pages_d import P as D
import seo

OUT = os.path.dirname(GEN) + "/"
for f in glob.glob(OUT + "*.html"):
    os.remove(f)
os.makedirs(OUT + "css", exist_ok=True)
shutil.copy(GEN + "/site.css", OUT + "css/site.css")
shutil.copy(GEN + "/motion.css", OUT + "css/motion.css")
os.makedirs(OUT + "js", exist_ok=True)
shutil.copy(GEN + "/motion.js", OUT + "js/motion.js")
shutil.copy(GEN + "/ui.js", OUT + "js/ui.js")

ALL = {**A, **B, **C, **D}
for fn, v in ALL.items():
    title, body = v[0], v[1]
    desc = seo.DESC.get(fn) or (v[2] if len(v) > 2 and v[2] else "APPro ERP de BraVo · CRM automotriz para centros de servicio.")
    script = v[3] if len(v) > 3 else ""
    lang = v[4] if len(v) > 4 else "es"
    with open(OUT + fn, "w") as f:
        f.write(lib2.page(fn, title, "\n".join(body), desc, lang, script))

# appro.html se unificó en APPro ERP: queda una página mínima que redirige (GitHub Pages; en Vercel redirige vercel.json)
open(OUT + "appro.html", "w").write('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>APPro ERP</title>'
    '<meta name="robots" content="noindex"><link rel="canonical" href="https://autopartespro.com/appro-erp.html">'
    '<meta http-equiv="refresh" content="0; url=appro-erp.html"></head><body><p><a href="appro-erp.html">APPro ERP</a></p></body></html>')

rows = "\n".join(f"| {fn} | {v[0]} |" for fn, v in sorted(ALL.items()))
open(OUT + "README.md", "w").write(f"""# Nuevo sitio APPro ERP

Rediseño de autopartespro.com con el sistema visual de la landing [/webinar-neumaticos/](https://autopartespro.com/webinar-neumaticos/):
Barlow Condensed (títulos en itálica, mayúsculas) + Manrope, azul `#002B49`, rojo `#E31B23`, hero con degradé gris y rueda, banda roja de cierre y pie azul.

Sitio estático (HTML + CSS, sin build). Se publica con GitHub Pages desde `main`.
Las imágenes, fotos del equipo y videos del WordPress anterior están copiados en `img/wp/` (misma estructura de carpetas que `wp-content/`);
las capturas de `img/` vienen de la carpeta de Drive de APPro ERP, con los datos de clientes difuminados.

## Páginas ({len(ALL)})
| Archivo | Título |
|---|---|
{rows}

## Pendientes
- Formularios (demo, partner, scanner, lanzamiento): falta conectarlos a un destino; hoy no envían.
- Página de gracias: no publica usuario y contraseña de la demo (en el WordPress están a la vista).
- `/precio/` (precios viejos START / APPro IA) no se replicó: contradice `/precios-*`.
""")
LLMS = """# APPro ERP

> APPro ERP es un software de gestión para centros de servicio automotriz: talleres mecánicos, lubricentros, gomerías, concesionarias y redes de servicio. Lo desarrolla BraVo Digital Solutions.

## Qué resuelve
- Recepción, orden de servicio y checklist digital de inspección.
- Cotizaciones y seguimiento de oportunidades de venta.
- Recordatorios por WhatsApp y email, y campañas con BMP.
- Stock precargado y gestión de stock por sucursal.
- Reportes gerenciales, API de integración y Power BI.
- ScanPro: escaneo de neumáticos con el celular.
- SophIA: asistente de inteligencia artificial para la posventa.
- APPro ERP: facturación, stock, cuentas corrientes, compras y posventa en un solo sistema.

## Páginas principales
- Inicio: https://autopartespro.com/
- APPro ERP: https://autopartespro.com/appro-erp.html
- APPro ERP: https://autopartespro.com/appro-erp.html
- ScanPro: https://autopartespro.com/scanpro.html
- SophIA: https://autopartespro.com/sophia.html
- BMP: https://autopartespro.com/bmp.html
- Precios por país: https://autopartespro.com/precios.html
- Soluciones por tipo de negocio: https://autopartespro.com/soluciones.html
- Casos de éxito: https://autopartespro.com/casos-de-exito.html
- Demo gratis: https://autopartespro.com/solicitud-de-demo.html

Actualizado: diciembre de 2026
"""
open(OUT + "llms.txt", "w", encoding="utf-8").write(LLMS)
print(len(ALL), "páginas")
