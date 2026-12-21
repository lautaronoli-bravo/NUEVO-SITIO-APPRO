# Nuevo sitio APPro (autopartespro.com) — contexto para Claude Code

Sitio estático (HTML + CSS + JS vanilla, sin framework ni build de Node) publicado con GitHub Pages desde `main` (raíz):
https://lautaronoli-bravo.github.io/NUEVO-SITIO-APPRO/

## Regla principal: no editar los .html a mano
Todos los `.html` (raíz y `pt/`), `css/site.css`, `css/motion.css` y `js/motion.js` se **generan** desde `_generador/`. Se edita el generador y se vuelve a construir:

```bash
python3 _generador/build.py          # 41 páginas en español + copia css/js + README.md
python3 _generador/i18n/apply.py     # genera pt/*.html (portugués de Brasil) desde las páginas ES
```

Requisitos: Python 3.10+ y `beautifulsoup4` (`pip install beautifulsoup4`). `build.py` borra y reescribe los `*.html` de la raíz.

## Estructura de `_generador/`
- `lib2.py` — layout y componentes: `header()`, `footer()`, `page()`, `hero()`, `sec()`, `titulo()`, `btn()`, `card()`, `grilla()`, `faq()`, `form()`, etc. Constantes: `SISTEMA` (https://approcrm.com/), `DEMO`, `WA`, banderas `FLAG_ES`/`FLAG_BR`, SVG `RUEDA`.
- `pages_a.py` — inicio, appro, bmp, scanpro, appro-erp, sophia (incluye la sección animada "Cómo funciona" con el celular).
- `pages_b.py` — precios (pestañas ar/mx/es/br/latam), casos de éxito, quiénes somos, partner, blog y notas, demo, gracias, login.
- `pages_c.py` — testimonios, tutoriales, scanner, checklist, soluciones, lanzamientos, academy y páginas legales.
- `content/` — textos legales y las 11 notas del blog.
- `site.css` — sistema de diseño (tokens tomados de la landing webinar-neumaticos): `--azul #002B49`, `--azul-2 #0A3A5E`, `--rojo #E31B23`, `--rojo-2 #C3141B`, `--ink #0C2236`, `--texto #33475B`, `--slate #64748B`, `--linea #DCE3EB`, `--gris-1/2/3`. Títulos Barlow Condensed 800 itálica mayúscula; cuerpo Manrope. Menú hamburguesa por debajo de 1180px.
- `motion.css` / `motion.js` — motion "motorsport": barra tacómetro, revelados `[data-r]`, rueda del hero, contadores, sección "Cómo funciona" con scroll (desktop) y autoplay (mobile). Respeta `prefers-reduced-motion`.
- `i18n/` — traducción PT-BR: `todo.json` (cadenas ES por índice) y `tr0.py`…`tr6.py` (`T = {índice: "texto PT"}`). `apply.py` reemplaza textos y atributos, ajusta rutas `../css`, invierte el selector de idioma y deja Precios en la pestaña Brasil. **Todo texto nuevo en ES necesita su traducción**: agregalo a un `tr*.py` (si es una cadena nueva, corré `i18n/extract.py` para regenerar `strings.json` y sumala a `todo.json`; o añadí un `trN.py` con el mapeo).

## Imágenes
- Las del WordPress anterior están copiadas en `img/wp/uploads/...` y `img/wp/plugins/...` (constantes `WP` en `lib2.py` y `PL` en `pages_c.py`). El sitio no depende de `autopartespro.com/wp-content`: no volver a enlazar imágenes remotas.
- `img()` pone `width/height` a toda imagen local (PNG, JPG, GIF, WebP).
- Las de `img/` vienen de Drive, con datos de clientes difuminados.

## Reglas de datos (organización BraVo)
- Nada de datos reales de clientes, patentes ni usuarios en código, capturas o commits: usar datos inventados (ej. "Cliente demo", "ABC 1D23").
- Sin claves ni tokens en el repo.
- Antes de un cambio grande: resumir el diseño y esperar confirmación.

## Pendiente
1. **Mobile**: mejorar usabilidad y diseño (ver propuesta abajo; confirmar alcance con Lautaro antes de codear).
2. **Modo claro/oscuro**: botón para alternar (ver propuesta abajo).
3. Definir a dónde envían los formularios (demo, partner, scanner). Hoy `onsubmit="return false"`.
4. Revisión de la traducción PT por un nativo (sobre todo precios y legales).

### Propuesta mobile (a validar)
- Barra de acción fija abajo (Demo + WhatsApp) en lugar del botón flotante de WhatsApp.
- Menú hamburguesa a pantalla completa: Soluciones desplegadas, "Ingresar a APPro" destacado, selector de idioma y de tema adentro.
- Hero: título más chico, CTAs a ancho completo, imagen/video con menos alto.
- Grillas largas (15 funcionalidades, logos, testimonios, planes) como carruseles horizontales con `scroll-snap` para acortar el scroll.
- Precios: pestañas de país desplazables y fijas al hacer scroll; plan "Popular" primero.
- Áreas táctiles ≥ 44px, texto base 16px, `loading="lazy"` y `width/height` en imágenes (evitar saltos de layout).
- Motion más liviano en mobile (sin líneas de velocidad; rueda más simple).
- Verificar con capturas a 360, 390 y 430px de ancho.

### Propuesta modo oscuro (a validar)
- Tema por variables CSS: `html[data-theme="dark"]` redefine los tokens (fondo `--ink`/`--azul`, texto claro, líneas y grises oscuros); hero y rueda con su versión oscura.
- Botón sol/luna en el header, al lado de las banderas (también dentro del menú mobile), con `aria-pressed` y etiqueta traducida ("Modo oscuro" / "Modo escuro").
- Arranca según `prefers-color-scheme` y recuerda la elección en `localStorage` (envuelto en try/catch); script inline en `<head>` para evitar el parpadeo.
- Revisar logo, mockups con fondo blanco y la banda roja de cierre en oscuro.
