import os, shutil, sys, re, glob
GEN = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, GEN)
import lib2
from pages_a import P as A
from pages_b import P as B
from pages_c import P as C

OUT = os.path.dirname(GEN) + "/"
for f in glob.glob(OUT + "*.html"):
    os.remove(f)
os.makedirs(OUT + "css", exist_ok=True)
shutil.copy(GEN + "/site.css", OUT + "css/site.css")
shutil.copy(GEN + "/motion.css", OUT + "css/motion.css")
os.makedirs(OUT + "js", exist_ok=True)
shutil.copy(GEN + "/motion.js", OUT + "js/motion.js")

ALL = {**A, **B, **C}
for fn, v in ALL.items():
    title, body = v[0], v[1]
    desc = v[2] if len(v) > 2 and v[2] else "APPro de BraVo · CRM automotriz para centros de servicio."
    script = v[3] if len(v) > 3 else ""
    lang = v[4] if len(v) > 4 else "es"
    with open(OUT + fn, "w") as f:
        f.write(lib2.page(fn, title, "\n".join(body), desc, lang, script))

rows = "\n".join(f"| {fn} | {v[0]} |" for fn, v in sorted(ALL.items()))
open(OUT + "README.md", "w").write(f"""# Nuevo sitio APPro

Rediseño de autopartespro.com con el sistema visual de la landing [/webinar-neumaticos/](https://autopartespro.com/webinar-neumaticos/):
Barlow Condensed (títulos en itálica, mayúsculas) + Manrope, azul `#002B49`, rojo `#E31B23`, hero con degradé gris y rueda, banda roja de cierre y pie azul.

Sitio estático (HTML + CSS, sin build). Se publica con GitHub Pages desde `main`.
Las imágenes, fotos del equipo y videos se cargan desde `autopartespro.com/wp-content/uploads/` (las del WordPress actual);
las capturas de `img/` vienen de la carpeta de Drive de APPro, con los datos de clientes difuminados.

## Páginas ({len(ALL)})
| Archivo | Título |
|---|---|
{rows}

## Pendientes
- Formularios (demo, partner, scanner, lanzamiento): falta conectarlos a un destino; hoy no envían.
- Página de gracias: no publica usuario y contraseña de la demo (en el WordPress están a la vista).
- `/precio/` (precios viejos START / APPro IA) no se replicó: contradice `/precios-*`.
""")
print(len(ALL), "páginas")
