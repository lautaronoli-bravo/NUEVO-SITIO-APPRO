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
- `pages_b.py` — precios (pestañas ar/mx/br/latam), casos de éxito, quiénes somos, partner, blog y notas, demo, gracias, login.
- `pages_c.py` — testimonios, tutoriales, scanner, checklist, soluciones, lanzamientos, academy y páginas legales.
- `pages_e.py` — etapa 2, páginas por función con la misma estructura (`pagina()`): cotizaciones-y-ordenes, facturacion-y-cuentas-corrientes, stock-e-inventario y turnos-recordatorios-y-reportes. Van en el menú Producto (`SOL`) y se enlazan entre sí y desde las pestañas del inicio. Sin precios ni contabilidad; textos y cifras de la presentación.
- `content/` — textos legales y las 11 notas del blog.
- `site.css` — sistema de diseño (tokens tomados de la landing webinar-neumaticos): `--azul #002B49`, `--azul-2 #0A3A5E`, `--rojo #E31B23`, `--rojo-2 #C3141B`, `--ink #0C2236`, `--texto #33475B`, `--slate #64748B`, `--linea #DCE3EB`, `--gris-1/2/3`. Títulos Barlow Condensed 800 itálica mayúscula; cuerpo Manrope. Menú hamburguesa por debajo de 1180px.
- `motion.css` / `motion.js` — motion "motorsport": barra tacómetro, revelados `[data-r]`, rueda del hero, contadores, sección "Cómo funciona" con scroll (desktop) y autoplay (mobile). Respeta `prefers-reduced-motion`.
- `ui.js` — interacción mobile (todo funciona sin JS; esto suma mejoras): menú a pantalla completa (Esc lo cierra, Soluciones desplegado), "Leer más" de la bajada del hero, barra de acción fija que se esconde al bajar, y puntos/contador/teclado de los carruseles.
- `i18n/` — traducción PT-BR: `todo.json` (cadenas ES por índice) y `tr0.py`…`tr6.py` (`T = {índice: "texto PT"}`). `apply.py` reemplaza textos y atributos, ajusta rutas `../css`, invierte el selector de idioma y deja Precios en la pestaña Brasil. **Todo texto nuevo en ES necesita su traducción**: agregalo a un `tr*.py` (si es una cadena nueva, corré `i18n/extract.py` para regenerar `strings.json` y sumala a `todo.json`; o añadí un `trN.py` con el mapeo).

## Imágenes
- Las del WordPress anterior están copiadas en `img/wp/uploads/...` y `img/wp/plugins/...` (constantes `WP` en `lib2.py` y `PL` en `pages_c.py`). El sitio no depende de `autopartespro.com/wp-content`: no volver a enlazar imágenes remotas.
- `img()` pone `width/height` a toda imagen local (PNG, JPG, GIF, WebP).
- Las de `img/` vienen de Drive, con datos de clientes difuminados.

## Reglas de datos (organización BraVo)
- Nada de datos reales de clientes, patentes ni usuarios en código, capturas o commits: usar datos inventados (ej. "Cliente demo", "ABC 1D23").
- Sin claves ni tokens en el repo.
- Antes de un cambio grande: resumir el diseño y esperar confirmación.

## Mobile (≤760px) y modo oscuro: hechos
- **Header ≤1180px**: logo + botón "Demo" con borde (no relleno: un solo botón rojo por pantalla) + hamburguesa. El menú abre a pantalla completa; tema e idioma van en la franja de abajo del menú.
- **WhatsApp**: botón redondo flotante (`.wa`) en escritorio y celular. Sin botón de demo flotante ni barra fija de abajo (se sacaron por agresivas).
- **Hero en celular (<960px)**: texto, después la imagen o collage y abajo los botones (`order` en site.css).
- **Hero**: bajadas de más de `LARGA` caracteres se cortan a 3 líneas con "Leer más". La imagen del hero carga sin `lazy`.
- **Collage** (`collage()` en lib2.py): ventana de escritorio + celular que van pasando capturas, solo CSS; se usa en Precios ("Así se ve APPro ERP"). Capturas de escritorio en `img/erp-*.jpg` (nombres y patentes difuminados).
- **Logos de clientes**: `img/clientes/*.png`, recortados de la lámina "Clientes" de la presentación (49 redes + 6 corporativos); lista en `CLIENTES_RED` y `CLIENTES_CORP` (pages_a.py). Los 24 de México (`CLIENTES_MX`) y los corporativos a color salen de la lámina 4 de la presentación de México; llevan `data-pais="mx"` y `pais.js` los pone primero para visitantes de México. Si llegan los logos oficiales a color de las marcas corporativas, reemplazar esos PNG.
- **Carruseles**: agregar la clase `carrusel` a una `grilla(...)` (o a `.telefonos`/`.marcas`) la vuelve carrusel con `scroll-snap` solo en mobile. Modificadores: `angosto` (tarjetas al 62%), `data-contador` ("Plan 1 de 4"). Debajo, ui.js arma la misma barra que Resultados: "←", "1 de N" con puntos y "Siguiente: <nombre>" (nombre del plan, título h3 o texto alternativo de la captura).
- **Precios**: pestañas de región en `.tabs-fijas` (sticky, en la sección `#planes`); en mobile el plan Popular va primero.
- `img()` pone `width/height` a todas las imágenes locales (`img/`, incluidas las de `img/wp/`).
- **Contacto**: no hay formularios. `contacto()` (lib2.py) arma un recuadro con "Agendá" (Calendly, `CAL`) y WhatsApp (`WA`); se usa en demo, partner, scanner y el webinar 2.6.
- **Redirecciones**: `vercel.json` lleva las 75 URLs del WordPress anterior (páginas, notas del blog, categorías, etiquetas y `/wp-content/...`) a las páginas nuevas. Si se agrega o renombra una página, revisar ahí.
- **Marca única APPro ERP**: el sistema se nombra siempre "APPro ERP" (no "APPro" suelto; sí "APPro IA 2.x" para versiones). `appro.html` es la página "CRM y fidelización", una función de APPro ERP. El menú Soluciones (`SOL` en lib2.py) lleva APPro ERP primero, después sus funciones y al final BraVo Boxes en pestaña nueva. La página APPro ERP no muestra precios (solo la tabla de qué incluye cada plan); los montos van en `precios.html`. Las citas textuales de clientes (testimonios) no se reescriben. El inicio sigue el orden de la presentación comercial APPro ERP (dic. 2026) y comparte bloques `ERP_*` con la página APPro ERP (`pages_a.py`). Ante dudas de datos o planes, manda la presentación.
- **Logo**: `img/logo-appro-erp.svg` (fondo claro) y `img/logo-appro-erp-blanco.svg` (fondo oscuro: modo oscuro y pie). Es una reconstrucción vectorial; si llega el original del diseñador, reemplazar esos dos archivos. El ícono de la pestaña sigue siendo el isotipo APPro (`LOGO`).
- Modo oscuro: `html[data-theme="dark"]` en `site.css`, botón `.tema`, preferencia en `localStorage`.

## Seguimiento y cookies
- `_generador/tracking.js` (se copia a `js/tracking.js`): aviso de cookies propio (ES/PT) y carga de etiquetas **solo con consentimiento**, guardado en `localStorage` (`appro-consent`). "Configurar cookies" en el pie lo reabre (`[data-cookies]`).
- Estadísticas: Hotjar 2519760, Yandex Metrica 83423674 y Google Tag Manager (consent mode `analytics_storage`). Marketing: Meta Pixel 1760549641174044, Perfit y GTM (`ad_storage`). GTM: los tres contenedores del WordPress (GTM-PF42HH75, GTM-P3DXNCNZ, GTM-KPT3RRB).
- La verificación de dominio de Meta va en el `<head>` de todas las páginas. El Universal Analytics viejo (UA-205254467-1) no se pasó: Google ya no lo procesa.
- **Conversions API de Meta**: función de Vercel `api/meta-evento.js` (Node.js 20, sin dependencias; Vercel no ejecuta .NET). Eventos `PageView`, `Contact` (clic en WhatsApp) y `Lead` (demo o Calendly), solo con consentimiento de Marketing. El navegador manda el mismo `event_id` al Pixel y a la función, y Meta deduplica. A Meta van: evento, event_id, URL, hora, IP, navegador y cookies `_fbp`/`_fbc`; nunca nombre, email ni teléfono. Solo acepta esos tres eventos y orígenes autopartespro.com o *.vercel.app. Variables en Vercel: `META_CAPI_TOKEN` (obligatoria, secreta), `META_TEST_EVENT_CODE`, `META_PIXEL_ID`, `META_GRAPH_VERSION` (por defecto v24.0). Sin token responde 503 y el Pixel sigue funcionando solo. En GitHub Pages no existe.
- "Trabajamos con": logos en `img/socios/` (AWS, Microsoft, Odoo, Meta, Claude), armados desde los paquetes `simple-icons`, `devicon` y `@lobehub/icons-static-svg`.

- BraVo Boxes: solo una tarjeta al final del inicio (`BOXES_CARD` en `pages_a.py`), con el contenido de su landing y enlace en pestaña nueva. Sin precios de Boxes en la web.
- Precios (Argentina y México): primero los planes con montos y debajo los bloques Software y Soporte ERP (`ERP_SOFT_SOP`, igual para todos los países).

## Tarjeta al compartir (Open Graph)
- `page()` (lib2.py) pone og:title, og:description, og:url, og:image (`img/og-es.jpg`, 1200×630) y `summary_large_image`. En `pt/`, `apply.py` los pasa a portugués: título traducido, descripción de `DESC_PT` (seo.py), `img/og-pt.jpg`, `og:locale` pt_BR.
- `SITE_URL` (lib2.py) es la dirección pública para las URLs absolutas: hoy GitHub Pages; **al pasar el DNS, cambiarla a https://autopartespro.com** y volver a construir.
- Inicio, tercera sección, solo Brasil (`solo-pt`; en español se sacó, la nota sigue en los dos idiomas): novedad "APPro ERP en Pirelli Conecta" (Brasil: palestra de Ricardo Drygala y Matias Borges y stand), con el reel de @appro_brasil (`ig_reel()` en lib2.py, `IG_APPRO_BR`) y enlaces a la nota `blog-appro-erp-en-pirelli-conecta` (`NOTA_PIRELLI` en pages_b.py, portadas `img/notas/pirelli-conecta.jpg` y `img/blog-pt/pirelli-conecta.jpg`; fotos del evento de Drive en `img/notas/pirelli/`, sin la lámina con banderas ni el volante de precios) y a pirelliconecta.com.br. El sitio de Pirelli Conecta es su tienda B2B: no tiene datos del evento; los textos son los que pasó BraVo.
- Inicio, solo Brasil (clase `solo-pt`, quinta sección en `pt/`): "E-commerce integrado ao seu negócio", APPro ERP + SpiritShop (logos `img/socios/spiritshop.svg` y `spiritshop-blanco.png` de spiritshop.com.br; textos de su sitio), con el reel `IG_SPIRIT` y la nota solo Brasil `blog-appro-erp-y-spiritshop` (`NOTA_SPIRIT`, noindex en español, portada `img/blog-pt/spiritshop.jpg`). Las notas aceptan `link=(texto, url)` para un botón externo.
- Inicio, en los dos idiomas (antes de SophIA): "APPro ERP en Latin Tyre Expo" (stand en Latin Tyre & Auto Parts Expo 2026, Panamá; logo `img/socios/latin-tyre-expo.png` y datos de latintyreautopartsexpo.com), con el reel `IG_LTE` y la nota `blog-appro-erp-en-latin-tyre-expo` (`NOTA_LTE`, en los dos idiomas; portadas `img/notas/latin-tyre-expo.jpg` y `img/blog-pt/latin-tyre-expo.jpg`).
- Nota solo Brasil `blog-appro-erp-en-expobor` (`NOTA_EXPOBOR`, Expobor 2026, datos de expobor.com.br, portada `img/blog-pt/expobor.jpg`, noindex en español) con el video de LinkedIn `LI_EXPOBOR`: `li_post(urn)` (lib2.py) y `tracking.js` ponen el iframe oficial de LinkedIn solo con consentimiento de Marketing.
- Clase `solo-es`: `apply.py` saca ese contenido en `pt/` (hoy sin uso).
- Asociaciones (`ASOCIACIONES` y `asociaciones()` en lib2.py): APPro ERP es miembro de UCON (Argentina), ANDELLAC (México) y ASSOBAN (Brasil). Logos de sus sitios en `img/socios/` (en blanco en el pie, "Miembro de"; en gris en la tarjeta `ASOC_CARD` del inicio, anteúltima, antes de BraVo Boxes) y nota `blog-appro-erp-en-las-asociaciones-del-sector` (`NOTA_ASOC`, portadas `img/notas/asociaciones.jpg` y `img/blog-pt/asociaciones.jpg`).
- Inicio, sección Play Store (va antes de "Lo que cambia en tu taller"): incluye el "+30% de facturación con el checklist" (antes era la primera pestaña de Resultados, que ahora arranca en Cotizaciones), con la captura del checklist en `.app-tarjeta` (marco de celular). Logo de ASSOBAN sin la textura de neumático (`img/socios/assoban.png`).
- Sin la ventana "Precios del bloque" (`erp-precios-pago`, `cotizacion-formas-pago`, `precios-por-pago`): se borraron; en su lugar van pantallas de PC de órdenes (`erp-ordenes-zoom`), cotización (`tab-cotizaciones`) y ventas (`tab-reportes`). No volver a usarlas.
- Resultados (pestañas del inicio): cada tarjeta lleva abajo una barra (`_res_nav()` en pages_a.py) con "←", "1 de 4" y puntos, y "Siguiente: …"; en el celular también se pasa deslizando (ui.js).
- Inicio: hero estilo AutoLeap (`HERO_FOTO` en pages_a.py): foto de taller `img/hero-taller.jpg` (provista por BraVo) con dos tarjetas flotantes de datos inventados. Debajo de "Trabajamos con", la sección "Así se ve APPro ERP" con el collage (`asi_se_ve()`, la misma de Precios). El video queda en la página APPro ERP.

## Versión por país
- `_generador/pais.js` (se copia a `js/pais.js`): grupos `ar`, `mx`, `br` y `latam` (cualquier otro país). Detección: función de Vercel `api/pais.js` (devuelve solo el código del encabezado `x-vercel-ip-country`, sin registrar nada); en GitHub Pages o si falla, zona horaria e idioma del navegador. Se guarda solo el código en `localStorage` (`appro-pais`).
- Precios abre en la pestaña del país. "Otros países" (`latam`, `ERP_PLANES_LATAM`): Software de Argentina con promoción pasado a USD con `TC_LATAM` = 1.550 ARS (Banco Nación, 22/12/2026), redondeado al dólar; Soporte ERP e implementación a cotizar. Si cambia el tipo de cambio, se actualiza `TC_LATAM`.
- Partners de implementación (`partner(pais, solo)` y `PARTNERS` en lib2.py): México **Avanguardia Tech** (implementación); Brasil **IT Brasil** (implementación; logo de itbrasil.com.br en `img/socios/it-brasil.png`, texto con datos de su sitio: 15 años, ERP y Odoo) y **SIGA 2R** (comercial y consultoría; logos claro y blanco de siga2r.com.br en `img/socios/siga2r*.png`). Ninguno es exclusivo: cada bloque dice "Partner no exclusivo" y el pie lo aclara. Cada uno va en la pestaña de su país en Precios (Brasil en `pt/precios`) y, solo para visitantes de ese país, en el inicio y el pie (`data-solo-pais`). Va en la pestaña México de Precios, en el inicio debajo de clientes y en el pie; en esos dos últimos solo para visitantes de México (`data-solo-pais="mx"`). El logo es una reconstrucción (ícono SVG + texto): reemplazar por el original cuando llegue.
- México: planes de la presentación de México (`ERP_PLANES_MX` en `pages_a.py`): Smart, Vision y Corporativo, sin Digital+, en M$N más IVA, con nota de Odoo SH. Sin fila de BraVo Boxes en la tabla de México.
- Brasil: planes de la presentación de Brasil (`ERP_PLANES_BR` en pages_a.py): ERP Vision desde R$ 3.900 por mes (hasta 2 sucursales, implementación a cotizar) y ERP Corporativo a cotizar. Sin leyenda de impuestos ("impuestos y vigencia a confirmar" en la presentación).
- Brasil: la primera visita abre `pt/`; si el visitante elige idioma con las banderas (`appro-idioma`), se respeta.
- Testimonios: `cita()` (pages_c.py) toma el país del final de la empresa ("… · México"); los del país del visitante pasan al principio. Un testimonio nuevo tiene que terminar con " · País".
- CRM y BMP: una sola página `appro.html` ("CRM, marketing y fidelización BMP"), con la sección de BMP en `#bmp`; `bmp.html` ya no existe y redirige ahí (vercel.json).
- Scanner de neumáticos (`scanner-de-neumaticos.html`, `scanpro.html`): oculto, sin menú ni enlaces y con noindex (`NOINDEX` en seo.py).
- Sin página: BraVo Academy y Actualización APPro IA (redirigen a APPro ERP). Las landings `software-para-*` existen pero no se enlazan (sin menú "Tipos de taller"). Quiénes somos sin Partners.
- Logos de clientes: todos en gris, en una marquesina de 3 filas que pasan solas en loop infinito (`marquesina_clientes()` en pages_a.py; se frena al pasar el mouse; con movimiento reducido queda fija con scroll). `pais.js` reparte los del país al principio de cada fila. Rio Claro (`data-pais="br"`).
- Blog en portugués: sin videos (están en español) y sin las imágenes con texto o pantallas en español. `apply.py` cambia las portadas por versiones traducidas en `img/blog-pt/` (mismo diseño de marca) y saca el resto. Para una nota nueva con imagen en español, sumar su portada traducida a `BLOG_IMG_PT`.
- Nota solo para Brasil `blog-novedades-appro-erp-brasil` (`NOTA_BR` en pages_b.py, video R9mjCisGMaY; debajo, en `pt/`, el reel de Instagram de @appro_brasil DW9vYP0j8rg en `.ig-reel[data-ig]`, que `tracking.js` inserta solo con consentimiento de Marketing; sin consentimiento muestra "Ver no Instagram" y "Configurar cookies"; Instagram no permite que arranque solo): la tarjeta lleva `solo-pt` (oculta en el blog en español) y la página en español es noindex; `apply.py` saca la clase y el noindex en `pt/` y le deja el video. En el marcado de las notas, una línea `!img/ruta.jpg|alt` inserta una imagen. No nombrar a los clientes en notas ni capturas, salvo los casos de éxito que BraVo pida.
- Capturas en portugués: `img/pt/` (recortadas de videos del sistema, con el logo y el nombre de la red tapados y los datos de clientes difuminados). `apply.py` (`CAP_PT`) las usa en `pt/` en lugar de `erp-ordenes-zoom`, `tab-compras` (en stock: `estoque.jpg`) y `tab-cotizaciones`. Ilustraciones con rótulos en portugués (`img/pt/areas-taller.jpg`, `mayoristas.jpg`, `red-talleres.jpg`, `ciclo-appro.png`) y capturas de SophIA con los globos en portugués (`img/pt/sophia-4..9.png`), todas por `CAP_PT`. App del celular en portugués (capturas de BraVo, sin barra del teléfono y con nombres, teléfonos, emails y patentes difuminados): `img/pt/app-ordenes`, `app-acciones`, `app-firma`, `app-productos`, `app-checklist`, `app-detalle`. También `app-home`, `app-multimedia`, `app-nueva-orden` y `app-patente` en portugués (alt según la captura, `ALT_APP`). La portada del video de APPro ERP (`conPlay-scaled.png`, notebook en español) se cambia en `pt/` por `img/pt/tablet-celular.png` (tablet y celular en portugués, fondo transparente) con un botón de play por CSS (`.con-play`).
- Casos de éxito: orden en español Milla, Polyllantas, Fazio, Michelin México y Rio Claro (`alternar()` en pages_b.py pone fondo y lado de la imagen); en `pt/`, apply.py pone Rio Claro primero y vuelve a alternar. Sin videos (tampoco en el inicio: ahí van cinco tarjetas de los casos en el mismo orden, con foto y bandera, que llevan a casos-de-exito; en `pt/` Rio Claro primero). La página CRM y fidelización no tiene el video de BMP. Arriba, tres casos con bandera del país (`caso()` en pages_b.py, en español y portugués): Rio Claro Pneus (Brasil, logo y foto de la tienda de Betim de rioclaropneus.com.br), Milla (Argentina), Polyllantas (México), Fazio (Argentina, logo de grupofazio.com.ar) y Michelin México (Sistema Michelin CRM para sus Car Center; foto de Tersa Llantas, cliente de la red, pero con el logo de Michelin, no el de Tersa), con su logo y la foto de una sucursal provista por BraVo. Banderas `FLAG_AR`, `FLAG_MX`, `FLAG_BR` en lib2.py. La clase `solo-pt` oculta contenido en español y `apply.py` la saca en `pt/`.
- Portugués: se escribe "implantação", no "implementação".
- Sin videos tutoriales: la página se sacó y `/videos-tutoriales` (y BraVo Academy) redirigen a APPro ERP (vercel.json).
- Selector "País" en el pie para cambiarlo a mano. Videos por idioma: `VIDEO_PT` en `i18n/apply.py` (APPro ERP en portugués: rSfmClJzA-4). El inicio en portugués usa `img/hero-taller-br.jpg` (la misma foto con una bandera de Brasil en la pared).

## Pendiente
1. Formularios con destino propio (CRM o API de la compañía) si se quiere volver a captar datos en la web. Hoy se contacta por Calendly o WhatsApp.
2. Revisión de la traducción PT por un nativo (sobre todo precios y legales).
3. Las landings `webinar-neumaticos` y `webinar-pneus` del WordPress (diciembre 2026) no tienen página en el sitio nuevo: hoy redirigen a APPro ERP (`/appro-erp.html` y `/pt/appro-erp.html`).
