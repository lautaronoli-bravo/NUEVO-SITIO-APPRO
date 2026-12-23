import re
from lib2 import *

P = {}

# ===================== HOME =====================
PROV = '<ul class="proveedores proveedores-logos">' + "".join(f'<li>{img(f"img/socios/{a}.svg", n)}</li>' for a, n in [("aws", "AWS"), ("microsoft", "Microsoft"), ("odoo", "Odoo"), ("meta", "Meta"), ("claude", "Claude")]) + '</ul>'
BP = '<div class="barra-pasos" aria-hidden="true"><i></i><i></i><i></i><i></i></div>'
PROCESO = f'''<section class="sec gris proceso" aria-labelledby="proc-t"><div class="wrap">
<div>{titulo("Cómo funciona", 'Del ingreso al <em>próximo turno</em>', "Así trabaja un centro de servicios con APPro ERP, de la recepción del vehículo al recordatorio del próximo servicio.").replace('<h2 class="display">', '<h2 class="display" id="proc-t">')}
<div class="pista">
<div class="paso"><b>1</b><h3>Recepción</h3><p>Buscás la patente, elegís el cliente y abrís la orden de servicio en segundos, desde la web o el celular.</p></div>
<div class="paso"><b>2</b><h3>Inspección</h3><p>Checklist digital con fotos: cada punto queda en OK, preventivo o cambio, con el próximo servicio por kilómetros o fecha.</p></div>
<div class="paso"><b>3</b><h3>Cotización</h3><p>Opciones de productos y servicios con el precio de cada forma de pago. El cliente aprueba y firma desde su celular.</p></div>
<div class="paso"><b>4</b><h3>Seguimiento</h3><p>La cotización y el informe salen por WhatsApp, y APPro ERP avisa solo cuando toca volver al taller.</p></div>
</div></div>
<div class="telefono-wrap"><div class="telefono" data-step="0" role="img" aria-label="Ejemplo en la app de APPro ERP: una orden de servicio que pasa por recepción, inspección, cotización y seguimiento">
<div class="pantalla"><div class="app-top"><img src="{LOGO}" alt=""><span>Centro de servicio demo<small>Nueva orden</small></span></div>
<div class="vista v0 on"><h4>Recepción</h4><span class="sub">Paso 1 de 4</span>{BP}<div class="campo">🔍 <span class="tipeo">AB 123 CD</span></div><div class="ficha"><div>Vehículo<b>Toyota Corolla</b>2022</div><div>Cliente<b>Cliente demo</b>Particular</div></div><div class="item">Orden de servicio <span class="est ok">Abierta</span></div></div>
<div class="vista v1"><h4>Inspección</h4><span class="sub">Paso 2 de 4</span>{BP}<div class="item">Frenos <span class="est ok">OK</span></div><div class="item">Neumáticos delanteros <span class="est pv">Preventivo</span></div><div class="item">Amortiguadores <span class="est ca">Cambio</span></div><div class="alerta"><i>km</i>Próximo servicio: 10.000 km</div></div>
<div class="vista v2"><h4>Cotización</h4><span class="sub">Paso 3 de 4</span>{BP}<div class="item">Amortiguadores x2 <span>$ 180.000</span></div><div class="item">Alineación y balanceo <span>$ 35.000</span></div><div class="item">Efectivo <span class="est ok">-10%</span></div><div class="total">Total con efectivo<b>$ 193.500</b>o 3 cuotas de $ 71.700</div></div>
<div class="vista v3"><h4>Seguimiento</h4><span class="sub">Paso 4 de 4</span>{BP}<div class="chat">Hola 👋 Tu cotización está lista. Podés aprobarla y firmarla desde este link.</div><div class="chat yo">¡Aprobada! Paso mañana a las 9.</div><div class="chat">Perfecto, te esperamos ✅</div><div class="alerta"><i>!</i>Recordatorio programado: próximo service</div></div>
</div></div></div>
</div></section>'''
LOGOS = ["2023/09/logo_00%02d_Capa-%d.jpg" % (n, n + 1) for n in [12, 11, 10, 9, 7, 2, 1, 0, 24, 23, 21, 20, 19, 18, 17, 16, 15]]
# Bloques compartidos entre el inicio y APPro ERP (mismo texto, misma traducción)
ERP_QUE = sec(dos(titulo("¿Qué es APPro ERP?", 'Un ERP pensado <em>desde el mostrador hasta el balance</em>', "Una misma plataforma conoce a tu cliente y a su vehículo, y cubre todas las necesidades del negocio de posventa. Lo que pasa en el taller alimenta a la administración, y lo que se factura alimenta el CRM.")
         + checks(["Checklist vehicular con IA", "Scanner de neumáticos", "Historial por vehículo y patente", "Recordatorios de retorno y fidelización", "Cotización con stock en el mostrador", "Cuentas corrientes, cobranzas y tesorería", "Compras con lectura de facturas por IA", "Inventario valorizado e informes impositivos"]),
         '<div class="erp-orbita" data-r="escala" aria-hidden="true"><div class="erp-anillo"></div>'
         '<div class="erp-centro"><b>APPro</b><span>ERP</span></div>'
         '<span class="erp-sat s1">01 · Taller y patio</span><span class="erp-sat s2">02 · CRM y fidelización</span>'
         '<span class="erp-sat s3">03 · Ventas y cobranzas</span><span class="erp-sat s4">04 · Compras y finanzas</span></div>'), "gris")
ERP_FRENTES = sec(titulo("Toda la operación en una plataforma", 'Cuatro frentes del negocio, <em>un solo ecosistema</em>', centro=True)
     + '<div class="erp-frentes" data-r="sube">' + grilla([card("01 · Taller y patio", "Ingreso, cotización, órdenes de servicio, checklist con IA, scanner de neumáticos y agenda."),
               card("02 · CRM y fidelización", "WhatsApp oficial de Meta, campañas, encuestas NPS, Mi Garage y programa de recompensas."),
               card("03 · Ventas y cobranzas", "Cuenta corriente, recibos, cheques, remitos, pedidos y precios por lista."),
               card("04 · Compras y finanzas", "Carga de facturas con IA, órdenes de compra, pagos, inventario valorizado y tesorería.")], "carrusel") + '</div>'
     + '<p class="bb-centro" style="margin-top:32px">SophIA, la inteligencia artificial de APPro ERP, atraviesa los cuatro frentes.</p>')
ERP_FIDEL = sec(titulo("Fidelización", 'Marketing, WhatsApp oficial y <em>clientes que vuelven</em>', centro=True)
     + grilla([card("WhatsApp API oficial de Meta", "Chat integrado y envíos masivos con plantillas aprobadas."),
               card("Marketing platform BMP", "Campañas segmentadas por servicio, vehículo y fecha de compra."),
               card("Encuestas NPS y recompensas", "Medí la experiencia de tus clientes y activá premios para el retorno.")], "g3 carrusel"))
ERP_PORTALES = sec(titulo("Portales y reportes", 'Transparencia para el cliente, el proveedor y <em>la gerencia</em>', centro=True)
     + grilla([card("Mi Garage", "Portal del cliente y de flotas: historial del vehículo y estado de cada orden, desde un QR."),
               card("Portal de proveedores", "Stock de varios proveedores, cotización de lo que no tenés y trazabilidad de cada pedido."),
               card("Reportes gerenciales", "Indicadores online de retorno, recurrencia y checklist, por sucursal y empresa.")], "g3")
     + '<div class="grilla g3" style="margin-top:40px">' + stat("42%", "De la facturación: clientes con más de una compra") + stat("48%", "De las visitas son recurrentes") + stat("+77%", "En ventas post-check") + '</div>', "gris")
ERP_SOPHIA = sec(dos(titulo("Inteligencia artificial", 'SophIA, <em>el cerebro del taller</em>', "Atraviesa los cuatro frentes del negocio: analiza las fotos del checklist, redacta mensajes para WhatsApp y lee facturas de proveedores.")
         + checks(["Análisis visual de daños y desgastes, con evidencia", "Redacción de mensajes y plantillas para WhatsApp", "Lectura de facturas para revisar y aprobar", "La persona siempre confirma: SophIA propone, el equipo decide"])
         + botones(btn("Conocé SophIA", "sophia.html", "linea")),
         img("2026/11/image-8.webp", "SophIA, la inteligencia artificial de APPro ERP")))
ERP_ACOMP = sec(titulo("Acompañamiento", 'Un equipo experto <em>te acompaña</em> para que el sistema rinda al 100%', centro=True)
     + grilla([linea("Configuración experta", "Empresas, maestros, listas de precios, usuarios y checklist."),
               linea("Carga inicial", "Migramos clientes, artículos y proveedores, más saldos iniciales."),
               linea("Capacitación", "Cortas, prácticas y grabadas por rol, con soporte directo por WhatsApp."),
               linea("Mejora continua", "Indicadores y plan de acción con las mejores prácticas del mercado llevadas a tus procesos.")], "g2 carrusel")
     + '<div class="grilla g2" style="margin-top:40px">' + card("Piloto y lanzamiento", "Empezamos por una sucursal y evaluás resultados antes de mover las demás. Lanzamos el día más tranquilo del mes.") + card("Plan escalonado", "Sumamos los módulos del ERP de forma gradual, a tu ritmo. Los equipos que completan la implementación reciben la certificación Bravo en estrategias digitales para el posventa automotriz.") + '</div>')

CHECK_DIF = sec(dos(titulo("Diferencial en el patio", 'Con poco margen en el producto, <em>el checklist vende los servicios</em>', "Fotos reales desde la fosa, analizadas por SophIA, con semáforo de prioridades: cambio urgente, preventivo o todo en orden. El scanner mide el desgaste de neumáticos y envía el resultado por WhatsApp.")
         + '<div class="grilla g2" style="margin-top:28px">' + stat("+30%", "Facturación") + stat("+40%", "Cotizaciones post-check") + '</div>'
         + botones(btn("Conocé el checklist", "checklist.html", "linea")),
         img("img/app-checklist.jpg", "Checklist digital en la app de APPro ERP")), "gris")
# Collage animado con pantallas de APPro ERP web y de la app: hero del inicio y "Así se ve APPro ERP" en Precios.
COLLAGE_ERP = collage([("img/erp-ordenes-zoom.jpg", "Gestión de órdenes en APPro ERP"), ("img/tab-reportes.jpg", "Ventas por sucursal y por día en APPro ERP"),
                       ("img/tab-cotizaciones.jpg", "Cotización de APPro ERP con una opción, sus servicios y todas las formas de pago"), ("img/tab-compras.jpg", "Carga de comprobantes de compra en APPro ERP")],
                      [("img/app-checklist.jpg", "Checklist en la app"), ("img/app-acciones.jpg", "Acciones de la orden en la app"), ("img/app-firma.jpg", "Firma del cliente en la app")],
                      "Capturas de APPro ERP en la computadora y en la app del celular")

# Sección "Así se ve APPro ERP" con el collage: en el inicio (debajo del hero) y en Precios.
def asi_se_ve(botones_html):
    return sec(dos(titulo("El sistema", 'Así se ve <em>APPro ERP</em>', "Órdenes, cotizaciones, cobros y clientes en la misma plataforma, en todos los planes. Te lo mostramos en una demo con los datos de tu taller.")
                   + botones_html, COLLAGE_ERP), "gris")

# Hero del inicio estilo AutoLeap: foto de un taller con tarjetas flotantes (datos inventados).
HERO_FOTO = ('<figure class="hero-foto">' + img("img/hero-taller.jpg", "Asesor de servicio mostrando una cotización en el celular a un cliente en el taller")
             + '<div class="hf hf-1" aria-hidden="true"><span class="hf-ico hf-wa">✓</span><span><b>Cotización enviada</b><small>Por WhatsApp · hace 1 min</small></span></div>'
             + '<div class="hf hf-2" aria-hidden="true"><span class="hf-ico">✓</span><span><b>Orden #1042 lista</b><small>Avisamos al cliente para retirar</small></span></div>'
             + '</figure>')

CLIENTES_RED = [('tedesco', 'Tedesco Neumáticos'), ('milla', 'Milla'), ('buen-puerto', 'Buen Puerto'), ('paul', 'Neumáticos Paul'), ('calzetta', 'Calzetta Neumáticos'), ('la-esquina', 'La Esquina del Neumático'), ('clebox', 'CleBox'), ('jrp', 'JRP Motors'), ('marsili', 'Marsili Neumáticos'), ('morina', 'Morina'), ('cumbre', 'Cumbre Neumáticos'), ('berelejis', 'Berelejis Neumáticos'), ('alin', 'Al&In'), ('los-mendocinos', 'Elásticos Los Mendocinos'), ('barein', 'Barein'), ('montero', 'Montero Neumáticos'), ('monutti', 'Mecánica Monutti'), ('martinez', 'Martínez Neumáticos'), ('delmenico', 'Delmenico Neumáticos'), ('corven-lanz', "Corven L'Anz"), ('fazio', 'Fazio'), ('gd', 'GD'), ('cyl', 'CyL Neumáticos'), ('litoral', 'Litoral Neumáticos'), ('cornaglia', 'Cornaglia'), ('ferreira', 'Neumáticos Ferreira'), ('rocca', 'Neumáticos Rocca'), ('gv-frenos', 'GV Frenos'), ('forlin', 'Forlin Neumáticos'), ('neumamundo', 'Neumamundo'), ('petrolauquen', 'Petrolauquen'), ('gomeria-central', 'Gomería Central'), ('rb', 'RB Neumáticos'), ('coscolla', 'Neumáticos Coscollá'), ('ater-check', 'Ater Check'), ('pons', 'Neumáticos Pons'), ('der-gummi', 'Der Gummi'), ('la-tuerca', 'La Tuerca Neumáticos'), ('neumarenas', 'Neumarenas'), ('il-cavallino', 'Il Cavallino Wheels'), ('larocca', 'Larocca'), ('austral', 'Austral Gomas'), ('atruck', 'Atruck'), ('antartida', 'Neumáticos Antártida Argentina'), ('auto-equipe', 'Auto Equipe'), ('ferez', 'Ferez'), ('dobboletta', 'Dobboletta Neumáticos'), ('service-point', 'Service Point'), ('giambruni', 'Neumáticos Giambruni')]
CLIENTES_MX = [('polyllantas', 'Polyllantas'), ('tanajara', 'Auto Partes Tanajara'), ('pongollantas', 'Pongollantas'), ('goller', 'Goller'), ('astrollantas', 'Astrollantas'), ('hiperllantas-bajio', 'Hiperllantas Bajío'),
               ('tersa', 'Tersa Llantas & Car Service'), ('55-drp', '55 DRP'), ('dyna-mate', 'Dyna-Mate centros de servicio'), ('grupo-bavi', 'Grupo Bavi'), ('najar', 'Najar Auto Service'), ('autocentro-guzman', 'Autocentro Guzmán'),
               ('llantas-dlago', "Llantas D'Lago"), ('piasa', 'Piasa'), ('eurollantas', 'Eurollantas'), ('servicio-1', 'Cliente de APPro ERP en México'), ('urbe', 'Urbe Speed TuneUp'), ('arizonacars', "Arizona Car's"),
               ('transberra', 'Transberra'), ('llansuser', 'Llansuser Servicio Total'), ('normallantas', 'Normallantas'), ('el-dorado', 'El Dorado'), ('agencia-llantera', 'Agencia Llantera'), ('marcas', 'Marcas Centro de Servicio Automotriz')]
CLIENTES_CORP = [('michelin', 'Michelin'), ('bridgestone', 'Bridgestone'), ('pirelli', 'Pirelli'), ('auto-tyre', 'Auto Tyre'), ('bosch-service', 'Bosch Service'), ('nexen', 'Nexen'), ('cooper-tires', 'Cooper Tires')]
def marquesina_clientes(filas=3):
    """Logos de clientes en 3 filas que pasan solas, en loop infinito (alternan dirección).
    Cada fila tiene dos grupos iguales; el segundo (aria-hidden) completa el loop. pais.js pone primero los del país."""
    logos = ([img(f"img/clientes/{a}.png", n) for a, n in CLIENTES_RED]
             + [img(f"img/clientes/{a}.png", n).replace("<img ", '<img data-pais="mx" ', 1) for a, n in CLIENTES_MX]
             + [img("img/clientes/rio-claro.png", "Rio Claro Pneus").replace("<img ", '<img data-pais="br" ', 1)])
    html = '<div class="marcas-deck marquesina">'
    for f in range(filas):
        grupo = "".join(logos[f::filas])
        copia = re.sub(r' alt="[^"]*"', ' alt=""', grupo)
        html += (f'<div class="mq-fila"><div class="mq-pista" style="--n:{len(logos[f::filas])}">'
                 f'<div class="mq-grupo">{grupo}</div><div class="mq-grupo" aria-hidden="true">{copia}</div></div></div>')
    return html + '</div>'


ERP_CLIENTES = sec(titulo("Clientes", 'Las redes líderes del sector <em>ya lo usan</em>', centro=True)
     + marquesina_clientes()
     + '<p class="rotulo" style="margin:40px 0 18px;text-align:center">Clientes corporativos</p>'
     + '<div class="marcas marcas-corp">' + "".join(img(f"img/clientes/{a}.png", n) for a, n in CLIENTES_CORP) + '</div>')

# ---------- Inicio: pestañas por resultado (estilo AutoLeap). Cifras y capturas de la presentación APPro ERP ----------
def _tab_panel(k, rot, h3, texto, items, enlace, imagen, alt, datos=(), cel=False):
    d = "".join(f'<div class="res-dato"><b>{n}</b><span>{t}</span></div>' for n, t in datos)
    return (f'<div class="res-panel" role="tabpanel" id="res-{k}" aria-labelledby="res-t-{k}"{"" if k == RES[0][0] else " hidden"}>'
            f'<div><p class="rotulo">{rot}</p><h3 class="display res-h">{h3}</h3><p class="res-texto">{texto}</p>'
            + checks(items) + (f'<div class="res-datos">{d}</div>' if d else "")
            + f'<a class="res-link" href="{enlace[0]}">{enlace[1]} →</a></div>'
            f'<div class="res-media{" cel" if cel else ""}">{img(imagen, alt)}</div>{_res_nav(k)}</div>')

def _res_nav(k):
    """Barra para pasar a la tarjeta anterior o siguiente (ui.js la activa; con teclado y deslizando en el celular)."""
    keys = [x for x, _ in RES]; i = keys.index(k); n = len(RES)
    ant, sig = RES[(i - 1) % n], RES[(i + 1) % n]
    puntos = "".join(f'<button type="button" class="res-punto{" on" if j == i else ""}" data-ir="{x}" aria-label="{t}"></button>' for j, (x, t) in enumerate(RES))
    return (f'<div class="res-nav"><button type="button" class="res-ant" data-ir="{ant[0]}" aria-label="Anterior: {ant[1]}">←</button>'
            f'<div class="res-cuenta"><span>{i + 1} de {n}</span><div class="res-puntos">{puntos}</div></div>'
            f'<button type="button" class="res-sig" data-ir="{sig[0]}"><small>Siguiente</small><span>{sig[1]} <b>→</b></span></button></div>')

RES = [("cot", "Cotizaciones"), ("vuelven", "Clientes que vuelven"), ("control", "Control gerencial"), ("compras", "Compras y tesorería")]
RESULTADOS = sec(titulo("Resultados", 'Lo que cambia <em>en tu taller</em>', "Software de gestión pensado para ahorrar tiempo, vender más servicios y hacer crecer la rentabilidad de tu centro de servicio.", centro=True)
    + '<div class="resultados"><div class="tabs res-tabs" role="tablist" aria-label="Resultados de APPro ERP">'
    + "".join(f'<button type="button" role="tab" id="res-t-{k}" aria-controls="res-{k}" aria-selected="{"true" if k == RES[0][0] else "false"}"{"" if k == RES[0][0] else " tabindex=\"-1\""}>{t}</button>' for k, t in RES) + '</div>'
    + _tab_panel("cot", "Cotizaciones", '<em>+40%</em> de cotizaciones post-check',
                 "Presupuestos rápidos, claros y profesionales. Tu cliente recibe la opción, sus servicios y todas las formas de pago por WhatsApp.",
                 ["Un solo presupuesto con productos, servicios y cada forma de pago", "Del presupuesto a la orden de servicio en un clic", "Medís la conversión: presupuestado, vendido y % de venta"],
                 ("cotizaciones-y-ordenes.html", "Conocé cotizaciones y órdenes"), "img/erp-ordenes-zoom.jpg", "Gestión de órdenes en APPro ERP: cada pedido con su estado, servicios y total")
    + _tab_panel("vuelven", "Clientes que vuelven", 'Marketing, WhatsApp oficial y <em>clientes que vuelven</em>',
                 "Recordatorios y campañas automáticas para que cada cliente vuelva al taller cuando le toca.",
                 ['<a href="appro.html">WhatsApp API oficial de Meta</a>: chat integrado y envíos masivos con plantillas aprobadas', '<a href="appro.html#bmp">Marketing BMP</a>: campañas por servicio, vehículo y fecha de compra', "Encuestas NPS y recompensas para activar el retorno"],
                 ("appro.html", "Conocé el CRM de APPro ERP"), "img/tab-fidelizacion.jpg", "Gestión de campañas en Marketing Platform BMP",
                 datos=[("48%", "de las visitas son recurrentes"), ("42%", "de la facturación: clientes con +1 compra")])
    + _tab_panel("control", "Control gerencial", 'Informes y auditoría para <em>dirigir el negocio</em>',
                 "Indicadores online de retorno, recurrencia y checklist, por sucursal y por empresa.",
                 ["Ventas, deudores, antigüedad, retenciones y Libro IVA", "Tabla dinámica con 21 dimensiones y 9 medidas", "Auditable: nada se borra, las correcciones son anulaciones con su motivo"],
                 ("turnos-recordatorios-y-reportes.html", "Conocé los reportes"), "img/erp-ordenes-zoom.jpg", "Gestión de órdenes en APPro ERP: cada pedido con su estado, servicios y total",
                 datos=[("+77%", "en ventas post-check")])
    + _tab_panel("compras", "Compras y tesorería", 'Facturas de proveedores <em>cargadas con IA</em>',
                 "SophIA lee las facturas de proveedores desde una foto o PDF y propone la carga para revisar y aprobar.",
                 ["Órdenes de compra: solicitud, aprobación y recepción", "Pagos a proveedores, retenciones y certificados", "Inventario valorizado, kardex y toma", "Tesorería: cajas, bancos y conciliación"],
                 ("sophia.html", "Conocé SophIA"), "img/tab-compras.jpg", "Carga de comprobantes de compra en APPro ERP")
    + '</div>', "gris")

# ---------- Inicio: flujo en pasos numerados ----------
def _paso(n, titulo_, sub, texto, imagen, alt):
    return (f'<li class="paso2"><span class="paso2-n" aria-hidden="true">{n}</span><div class="paso2-card">'
            f'<div><h3 class="display">{titulo_}</h3><p class="paso2-sub">{sub}</p><p>{texto}</p></div>'
            f'<div class="paso2-media">{img(imagen, alt)}</div></div></li>')

IA_FIDEL = sec(titulo("IA y fidelización", 'Inteligencia artificial y <em>clientes que vuelven</em>', centro=True)
     + '<div class="grilla g2 ia-fidel">'
     + '<div class="card"><p class="rotulo">SophIA</p><h3>El cerebro del taller</h3>'
     + checks(["Analiza las fotos del checklist y marca daños y desgastes", "Redacta mensajes y plantillas para WhatsApp", "Lee las facturas de proveedores para revisar y aprobar", "SophIA propone, el equipo decide"])
     + botones(btn("Conocé SophIA", "sophia.html", "linea")) + '</div>'
     + '<div class="card"><p class="rotulo">Fidelización</p><h3>Marketing BMP y WhatsApp oficial</h3>'
     + checks(["WhatsApp API oficial de Meta: chat y envíos con plantillas aprobadas", "Campañas segmentadas por servicio, vehículo y fecha de compra", "Encuestas NPS y recompensas para que vuelvan"])
     + botones(btn("Conocé CRM y fidelización", "appro.html", "linea")) + '</div></div>')
PASOS = sec(titulo("Cómo funciona", 'Del ingreso al <em>próximo turno</em>', "Así trabaja un centro de servicios con APPro ERP, de la recepción del vehículo al recordatorio del próximo servicio.", centro=True)
    + '<ol class="pasos2">'
    + _paso(1, "Recepción", "La patente completa el vehículo", "Buscás la patente, elegís el cliente y abrís la orden de servicio en segundos, desde la web o el celular.", "img/app-patente.jpg", "App de APPro ERP: nueva orden por patente y alta del vehículo")
    + _paso(2, "Inspección", "Checklist con fotos y semáforo", "Cada punto queda en OK, preventivo o cambio, con fotos, videos y audios, y el próximo servicio por kilómetros o fecha.", "img/app-acciones.jpg", "Acciones de la orden en la app: checklist, escaneo de neumáticos, firma y multimedia")
    + _paso(3, "Cotización", "Todas las formas de pago", "Sumás productos y servicios con el precio de cada forma de pago. El cliente aprueba desde su celular.", "img/app-productos.jpg", "Productos y servicios agregados a la orden en la app de APPro ERP")
    + _paso(4, "Firma y seguimiento", "El cliente firma y vuelve", "El cliente y el técnico firman en la app. La cotización y el informe salen por WhatsApp, y APPro ERP avisa solo cuando toca volver al taller.", "img/app-firma.jpg", "Firma de conformidad en la app de APPro ERP")
    + '</ol>' + botones(btn("Solicitá una demo", DEMO), btn("Conocé APPro ERP", "appro-erp.html", "linea")).replace('class="botones"', 'class="botones" style="justify-content:center;margin-top:40px"'))

APP_PANTALLAS = [("home", "App de APPro ERP: inicio con órdenes, catálogos, clientes y talleres"),
                 ("nueva-orden", "App de APPro ERP: nueva orden por patente y cliente"),
                 ("acciones", "App de APPro ERP: acciones de la orden"),
                 ("checklist", "App de APPro ERP: checklist de alineación y balanceo"),
                 ("multimedia", "App de APPro ERP: videos y audios de la orden"),
                 ("firma", "App de APPro ERP: firma de conformidad del cliente")]
# ---------- Inicio: tarjeta de BraVo Boxes (producto aparte). Contenido de su landing; abre en pestaña nueva. Sin precios. ----------
ASOC_CARD = sec('<a class="asoc-card" href="blog-appro-erp-en-las-asociaciones-del-sector.html">'
    '<div><p class="rotulo">Asociaciones del sector</p><h2 class="display">Miembros de <em>UCON, ANDELLAC y ASSOBAN</em></h2>'
    '<p>Participamos activamente en las asociaciones de neumáticos de Argentina, México y Brasil.</p><span class="btn btn-linea">Leer la nota</span></div>'
    + '<div class="asoc-logos">' + "".join(img(src, n + " · " + pais) for n, pais, u, src in ASOCIACIONES) + '</div></a>', "gris")

BOXES_CARD = sec('<div class="boxes-card">'
    + '<div class="boxes-txt"><p class="rotulo">BraVo Boxes · IA aplicada a la posventa</p>'
    + '<h2 class="cond">Tu organización, <em>optimizada con IA</em></h2>'
    + '<p>Una capa de inteligencia sobre tu sistema de gestión: si usás APPro ERP, Boxes lee lo que ya cargás y cada noche te deja los números al día.</p>'
    + '<ul class="boxes-mods">'
    + '<li><b>Gestión</b>Tu negocio, medido cada mañana: ventas, ticket, descuentos, stock y retorno de clientes.</li>'
    + '<li><b>PricePro</b>El precio justo, producto por producto, frente a tu competencia.</li>'
    + '<li><b>Mercado</b>Qué pasa afuera de tu taller: quién está más barato y dónde estás vos.</li>'
    + '<li><b>SophIA</b>Preguntale a tu negocio y te responde con tus propios números.</li></ul>'
    + f'<a class="btn btn-rojo" href="{BOXES}" target="_blank" rel="noopener">Conocé BraVo Boxes <span aria-hidden="true">↗</span></a></div>'
    + '<figure class="boxes-fig">' + img("img/boxes-gestion.jpg", "Módulo Gestión de BraVo Boxes: indicadores del negocio por sucursal") + '</figure>'
    + '</div>')

# Solo Brasil (solo-pt): Expobor (con el video de LinkedIn) y Pirelli Conecta (con el reel). Inicio y blog en pt/.
EVENTOS_BR = sec(titulo("Novedades · Eventos", 'Estuvimos en <em>Expobor, Pirelli Conecta y Latin Tyre Expo</em>', centro=True)
      + '<div class="grilla g3 eventos">'
      + '<div class="card"><p class="rotulo">Brasil · Agosto 2026</p><h3>Expobor 2026</h3>'
      + '<p>Presentes en la mayor feria de la industria del caucho de América Latina: 9.500 visitantes y 200 marcas expositoras.</p>'
      + botones(btn("Leer la nota", "blog-appro-erp-en-expobor.html", "linea") + f'<a class="btn btn-linea" href="{EXPOBOR}" target="_blank" rel="noopener">Expobor ↗</a>')
      + li_post(LI_EXPOBOR) + '</div>'
      + '<div class="card"><p class="rotulo">Brasil · Abril 2026</p><h3 class="h3-logo"><img src="img/socios/pirelli.png" alt="Pirelli" width="600" height="128" loading="lazy"> Conecta</h3>'
      + '<p>Palestra de Ricardo Drygala y Matias Borges sobre los servicios de APPro ERP y un stand con nuestros productos.</p>'
      + botones(btn("Leer la nota", "blog-appro-erp-en-pirelli-conecta.html", "linea") + '<a class="btn btn-linea" href="https://www.pirelliconecta.com.br" target="_blank" rel="noopener">Pirelli Conecta ↗</a>')
      + ig_reel() + '</div>'
      + '<div class="card"><p class="rotulo">Panamá · Julio 2026</p><h3>SpiritShop en Latin Tyre Expo</h3>'
      + '<p>En Latin Tyre Expo presentamos el e-commerce integrado con SpiritShop, especialista en el sector automotriz, para vender también por internet.</p>'
      + botones(btn("Leer la nota", "blog-appro-erp-y-spiritshop.html", "linea") + f'<a class="btn btn-linea" href="{SPIRIT}" target="_blank" rel="noopener">SpiritShop ↗</a>')
      + ig_reel(IG_SPIRIT) + '</div></div>'
      # 1° Encuentro Nacional del Neumático (Argentina): tarjeta fina con la nota.
      + '<a class="caso-fina evento-fina" href="blog-appro-erp-en-el-encuentro-nacional-del-neumatico.html">'
      + img("img/blog-pt/encuentro-neumatico.jpg", "1° Encuentro Nacional del Neumático", "caso-fina-foto")
      + '<div class="caso-fina-txt"><p class="rotulo">' + FLAG_AR + ' Argentina · Octubre 2026</p>'
      + '<h3>1° Encuentro Nacional del Neumático</h3>'
      + '<p>Invitados por FAN, UCON y ARAN, Matías Borges habló de cómo proteger la rentabilidad en una economía abierta y digitalizada.</p></div>'
      + '<span class="caso-fina-ir">Leer la nota →</span></a>', "gris solo-pt")

# Solo español (solo-es): Latin Tyre Expo y Pirelli Conecta, arriba de las notas en blog.html (las dos notas están en español).
EVENTOS_ES = sec(titulo("Novedades · Eventos", 'Estuvimos en <em>Latin Tyre Expo, el Encuentro del Neumático y Pirelli Conecta</em>', centro=True)
      + '<div class="grilla g3 eventos">'
      + '<div class="card"><p class="rotulo">Panamá · Julio 2026</p><h3>Latin Tyre &amp; Auto Parts Expo</h3>'
      + '<p>Stand propio en la exposición más grande de autopartes, lubricantes y neumáticos de América Latina.</p>'
      + botones(btn("Leer la nota", "blog-appro-erp-en-latin-tyre-expo.html", "linea") + f'<a class="btn btn-linea" href="{LTE}" target="_blank" rel="noopener">Latin Tyre Expo ↗</a>')
      + ig_reel(IG_LTE) + '</div>'
      + '<div class="card"><p class="rotulo">Córdoba · Octubre 2026</p><h3>1° Encuentro Nacional del Neumático</h3>'
      + '<p>Invitados por FAN, UCON y ARAN, Matías Borges habló de cómo proteger la rentabilidad en una economía abierta y digitalizada.</p>'
      + botones(btn("Leer la nota", "blog-appro-erp-en-el-encuentro-nacional-del-neumatico.html", "linea") + '<a class="btn btn-linea" href="https://ucon.com.ar" target="_blank" rel="noopener">UCON ↗</a>')
      + ig_reel(IG_UCON) + '</div>'
      + '<div class="card"><p class="rotulo">Brasil · Abril 2026</p><h3 class="h3-logo"><img src="img/socios/pirelli.png" alt="Pirelli" width="600" height="128" loading="lazy"> Conecta</h3>'
      + '<p>Palestra de Ricardo Drygala y Matias Borges sobre los servicios de APPro ERP y un stand con nuestros productos.</p>'
      + botones(btn("Leer la nota", "blog-appro-erp-en-pirelli-conecta.html", "linea") + '<a class="btn btn-linea" href="https://www.pirelliconecta.com.br" target="_blank" rel="noopener">Pirelli Conecta ↗</a>')
      + ig_reel() + '</div></div>', "solo-es")

# Solo Brasil (solo-pt): tarjeta fina del caso Rio Claro, arriba de "Así se ve".
RIO_CLARO_FINA = sec('<a class="caso-fina" href="casos-de-exito.html">'
      + img("img/casos/rio-claro-loja.jpg", "Tienda de Rio Claro Pneus en Betim, Brasil", "caso-fina-foto")
      + '<div class="caso-fina-txt"><p class="rotulo">' + FLAG_BR + ' Caso de éxito · Brasil</p>'
      + '<p class="caso-fina-logo"><img src="img/casos/rio-claro-logo.svg" alt="Rio Claro Pneus" width="1363" height="285" class="solo-claro" loading="lazy"><img src="img/casos/rio-claro-logo-blanco.svg" alt="Rio Claro Pneus" width="1363" height="285" class="solo-oscuro" loading="lazy"></p>'
      + '<h3>Implementación exitosa en el tiempo previsto</h3>'
      + '<p>Empezó por lo comercial y administrativo y hoy suma fidelización, marketing y datos con IA.</p></div>'
      + '<span class="caso-fina-ir">Ver el caso →</span></a>', "chica solo-pt")

home = [
  hero("BraVo Digital Solutions", '<span class="pre">Gestión inteligente para centros de servicio automotriz</span>APPro <em>ERP</em>',
      "El sistema que cubre todo el flujo administrativo, financiero y comercial del posventa automotriz. Único en Latinoamérica.",
      btn("Solicitá una demo", DEMO) + btn("Conocé APPro ERP", "appro-erp.html", "linea"),
      HERO_FOTO),
  '<div class="franja"><div class="wrap"><p class="rotulo">Trabajamos con</p>' + PROV + '</div></div>',
  RIO_CLARO_FINA,
  asi_se_ve(botones(btn("Conocé APPro ERP", "appro-erp.html", "linea"))),
  # Solo Brasil (solo-pt): Expobor y Pirelli Conecta juntos (EVENTOS_BR en pages_a.py; también en el blog).
  EVENTOS_BR,
  sec(grilla([stat("+12", "Años de experiencia vertical"), stat("+800", "Centros de servicio operando"), stat("9", "Países de América Latina"),
             stat("+30%", "Incremento de ticket promedio"), stat("+2M", "Órdenes de servicio generadas"), stat("+1,3M", "Clientes creados")], "g3")
     + '<p class="recomendado" style="margin-top:36px">Recomendado y desarrollado especialmente para <b>gomerías, llanteras, llanterías, servitecas, vulcanizadoras, lubricentros, talleres mecánicos y redes multisucursal</b>.</p>'
     + '<div class="botones" style="justify-content:center;margin-top:24px">' + btn("Conocé APPro ERP", "appro-erp.html") + btn("Ver precios", "precios.html", "linea") + '</div>', "chica"),
  sec(dos(titulo("App para el técnico", 'Ahora disponible <em>en Play Store</em>', "Órdenes, checklist, escaneo de neumáticos, firma y multimedia desde el celular del técnico.")
         + '<div class="res-datos"><div class="res-dato"><b>+30%</b><span>de facturación con el checklist</span></div></div>'
         + checks(['<a href="checklist.html">Checklist digital</a> con fotos, videos y audios', 'Cambio urgente, preventivo o todo en orden, con el próximo servicio programado',
                   'El scanner mide el desgaste de neumáticos y envía el resultado por WhatsApp'])
         + play_badge(),
         '<div class="app-tarjeta">' + img("img/app-checklist.jpg", "Checklist de APPro ERP en la app: alineación y balanceo con OK, preventivo o cambio") + '</div>')
     + '<div class="telefonos carrusel angosto" style="margin-top:40px">' + "".join(img(f"img/app-{a}.jpg", t) for a, t in APP_PANTALLAS) + '</div>', "gris"),
 RESULTADOS,
  # Solo español (solo-es): Latin Tyre Expo y el 1° Encuentro Nacional del Neumático (FAN, UCON y ARAN), con sus videos.
  sec(titulo("Novedades · Eventos", 'Estuvimos en <em>Latin Tyre Expo y el Encuentro Nacional del Neumático</em>', centro=True)
      + '<div class="grilla g2 eventos">'
      + '<div class="card"><p class="rotulo">Panamá · Julio 2026</p><h3>Latin Tyre &amp; Auto Parts Expo</h3>'
      + '<p>Stand propio en la exposición más grande de autopartes, lubricantes y neumáticos de América Latina.</p>'
      + botones(btn("Leer la nota", "blog-appro-erp-en-latin-tyre-expo.html", "linea") + f'<a class="btn btn-linea" href="{LTE}" target="_blank" rel="noopener">Latin Tyre Expo ↗</a>')
      + ig_reel(IG_LTE) + '</div>'
      + '<div class="card"><p class="rotulo">Córdoba · Octubre 2026</p><h3>1° Encuentro Nacional del Neumático</h3>'
      + '<p>Invitados por FAN, UCON y ARAN, Matías Borges habló de cómo proteger la rentabilidad en una economía abierta y digitalizada.</p>'
      + botones(btn("Leer la nota", "blog-appro-erp-en-el-encuentro-nacional-del-neumatico.html", "linea") + '<a class="btn btn-linea" href="https://ucon.com.ar" target="_blank" rel="noopener">UCON ↗</a>')
      + ig_reel(IG_UCON) + '</div></div>', "gris solo-es"),
 IA_FIDEL,
 ERP_CLIENTES,
 sec(partner("mx", True) + partner("br", True), "chica"),
 # Casos de éxito (sin videos), en el mismo orden que casos-de-exito.html; en pt/, apply.py pone Rio Claro primero.
 sec(titulo("Casos de éxito", 'Redes que <em>crecen</em> con nosotros') + '<div class="grilla g5 carrusel caso-cards">' + '<a class="card caso-card" data-caso="milla" href="casos-de-exito.html">' + img("img/casos/milla-sucursal.jpg", "Sucursal de Milla en Argentina") + '<div><p class="caso-pais">' + FLAG_AR + '<span>Argentina</span></p><h3>Milla</h3><p>Más de 10 años con APPro ERP y ahora con BraVo Boxes.</p></div></a>' + '<a class="card caso-card" data-caso="polyllantas" href="casos-de-exito.html">' + img("img/casos/polyllantas-sucursal.jpg", "Sucursal de Polyllantas en Azcapotzalco, Ciudad de México") + '<div><p class="caso-pais">' + FLAG_MX + '<span>México</span></p><h3>Polyllantas</h3><p>Más servicios con el checklist digital, desde hace más de 5 años.</p></div></a>' + '<a class="card caso-card" data-caso="fazio" href="casos-de-exito.html">' + img("img/casos/fazio-sucursal.jpg", "Centro de servicios Fazio en Argentina") + '<div><p class="caso-pais">' + FLAG_AR + '<span>Argentina</span></p><h3>Fazio</h3><p>Pionero en incorporar tecnología al taller.</p></div></a>' + '<a class="card caso-card" data-caso="michelin" href="casos-de-exito.html">' + img("img/casos/michelin-tersa.jpg", "Tersa Llantas, cliente de la red Michelin México") + '<div><p class="caso-pais">' + FLAG_MX + '<span>México</span></p><h3>Michelin México</h3><p>Fidelización con inspección profesional del vehículo.</p></div></a>' + '<a class="card caso-card" data-caso="rio-claro" href="casos-de-exito.html">' + img("img/casos/rio-claro-loja.jpg", "Tienda de Rio Claro Pneus en Betim, Brasil") + '<div><p class="caso-pais">' + FLAG_BR + '<span>Brasil</span></p><h3>Rio Claro Pneus</h3><p>Implementación exitosa en el tiempo previsto.</p></div></a>' + '</div>' + botones(btn("Ver casos de éxito", "casos-de-exito.html", "linea")), "gris"),
]
P["index.html"] = ("APPro ERP · Gestión inteligente para centros de servicio automotriz", home, "APPro ERP es el sistema que cubre todo el flujo administrativo, financiero y comercial del posventa automotriz. Único en Latinoamérica.")

# ===================== APPRO =====================


# ===================== CRM Y FIDELIZACIÓN (función de APPro ERP) =====================
P["appro.html"] = ("CRM, marketing y fidelización BMP · APPro ERP", [
 hero("APPro ERP · CRM, marketing y fidelización BMP", '<span class="pre">CRM y marketing BMP:</span>clientes que <em>vuelven</em>',
      "Conocé a cada cliente y a su vehículo, cotizá por WhatsApp y automatizá el retorno al taller con BMP, la plataforma de marketing con IA. CRM, marketing y fidelización vienen incluidos en APPro ERP.",
      btn("Solicitá una demo", DEMO) + btn("Consultá por WhatsApp", WA, "linea"), img("2025/08/Diseno-sin-titulo-1.gif", "APPro ERP en acción")),
 sec(grilla([linea("Clientes y vehículos", "Gestioná la información de tus clientes y sus vehículos en el mismo lugar."),
             linea("Checklist con SophIA", "Realizá un checklist digital de manera rápida y efectiva con ayuda de SophIA, nuestra asistente de inteligencia artificial."),
             linea("Recordatorios automáticos", "Automatizá procesos dentro de tu taller y enviá recordatorios automáticos a tus clientes para que sepan cuándo deben regresar.")]), "chica"),
 sec(dos(titulo("Del ingreso a la firma", 'Poné la patente y <em>se completan solos los datos del cliente</em>') +
         checks(["Registrá la información de tu cliente y su vehículo con inteligencia artificial.", "Realizá un checklist digital completo con la medición de neumáticos desde cualquier dispositivo móvil.", "Cotizá de manera automática con todos tus métodos de pago.", "Firmá de manera digital las cotizaciones emitidas."]) + '<div class="botones" style="margin-top:24px">' + btn("Solicitá más información", DEMO) + '</div>',
         img("2025/08/INTELIGENCIA-ARTIFICIAL-1.gif", "SophIA en APPro ERP")), "gris"),
 sec('<div class="telefonos carrusel angosto">' + "".join(img(f"img/{n}.jpg", a) for n, a in [("app-nueva-orden", "Nueva orden por patente"), ("app-checklist", "Checklist de inspección"), ("app-acciones", "Acciones de la orden"), ("app-firma", "Firma de conformidad")]) + '</div>'
),
 ERP_FIDEL,
 ERP_PORTALES,
 sec(titulo("Marketing BMP", 'Medí el retorno de las campañas y comunicaciones <em>enviadas a tus clientes</em>', "Vos tenés la opción de definir qué alertas querés que se envíen por WhatsApp y cuáles por mail.", centro=True), "azul", id_="bmp"),
 sec(grilla([f'<div class="linea-top"><h3>Qué es BMP</h3><p>BMP (Bravo Marketing Platform) es la solución diseñada para transformar la experiencia posventa mediante comunicaciones oportunas, relevantes y automatizadas. Desde mantenimientos preventivos hasta promociones exclusivas, BMP permite generar alertas y recordatorios que fortalecen la relación con tus clientes, sin intervención manual.</p></div>',
             f'<div class="linea-top"><h3>Con SophIA BraVo</h3><p>Gracias a la inteligencia de SophIA BraVo, podés segmentar tu base de datos con simples instrucciones, generar contenido estratégico y ejecutar campañas multicanal de forma ágil y efectiva. Todo esto en sincronía con la información operativa de APPro ERP, garantizando una gestión integral de marketing desde el primer contacto hasta la recompra.</p></div>'], "g2")),
 sec(titulo("Funcionalidades clave", 'Funcionalidades clave <em>de BMP</em>')
     + grilla([card_num("01", "Alertas automáticas personalizadas", "Comunicación proactiva con tus clientes sobre mantenimientos, vencimientos, inspecciones y más. Totalmente automatizado desde APPro ERP."),
               card_num("02", "Campañas segmentadas de alto impacto", "Llegá al público correcto en el momento ideal. Segmentá tu base por historial, tipo de vehículo, frecuencia de visita y más."),
               card_num("03", "Asistencia con IA por SophIA BraVo", "Generá contenido profesional con simples instrucciones. Desde textos promocionales hasta mensajes listos para enviar por WhatsApp."),
               card_num("04", "Canales integrados: WhatsApp y email", "Enviá mensajes directamente desde BMP utilizando los canales que tus clientes ya usan. Sin salir del ecosistema APPro ERP.", True)], "g2"), "gris"),
 sec(dos(titulo("Retorno", 'APPro ERP te permite medir <em>el retorno</em> sobre la inversión publicitaria', "Con BMP medí tus campañas de Google, Meta y WhatsApp, y aumentá el ticket promedio y las cotizaciones con la herramienta de inspección más eficiente del mercado."),
         img("2025/09/APPro-SEP25-Original.pptx.png", "Reporte de retorno en APPro ERP")), "azul"),
 sec(titulo("Etapas", 'Una herramienta para <em>cada momento</em> del cliente')
     + grilla([card_num("01", "Preventa y prospección", "Registrá la información de tus clientes en minutos y ofrecele un seguimiento comercial."),
               card_num("02", "Atención en el centro de servicios", "Visualizá y organizá las tareas del centro de servicio con el mejor CRM automotriz."),
               card_num("03", "Posventa", "Los clientes particulares o flotas podrán acceder al historial de mantenimiento de sus vehículos."),
               card_num("04", "Reportes", "Reportes automáticos sobre tu negocio, en tiempo real, para tomar mejores decisiones.", True)], "carrusel")),
 sec(titulo("Módulos", 'Más allá <em>del taller</em>')
     + grilla([linea("Integraciones", "Integrable con ERP, Mercado Libre, Mercado Pago, Mailchimp, Survey Monkey y otras plataformas que permiten automatizar los procesos."),
               linea("Marketing digital", "Aumentá las solicitudes de presupuesto y medí el retorno de inversión en marketing."),
               linea("Gestión de citas", "Permití que tus clientes autogestionen turnos o que los empleados organicen la agenda de manera profesional."),
               linea("CRM – Prospección", "El equipo comercial podrá gestionar las oportunidades de venta de manera organizada y podrá proyectar el cierre de negocios.")]), "gris"),
 sec(titulo("Todo en un solo sistema", 'El CRM es parte de <em>APPro ERP</em>', "Taller, ventas, compras y finanzas conectados con tus clientes. Conocé todo lo que incluye.", centro=True)
     + '<div class="botones" style="justify-content:center">' + btn("Conocé APPro ERP", "appro-erp.html") + btn("Solicitá una demo", DEMO, "linea") + '</div>'),
], "CRM, marketing y fidelización BMP de APPro ERP: clientes y vehículos, cotización por WhatsApp, recordatorios, campañas con IA por WhatsApp y email, encuestas NPS y Mi Garage.")


# ===================== SCANPRO =====================
P["scanpro.html"] = ("ScanPro – Escáner de neumáticos", [
 hero("Herramienta que impulsa tus ventas", '<span class="pre">ScanPro te permite</span>escanear neumáticos <em>en segundos</em>',
      "Este sistema permite escanear la patente y los neumáticos con un dispositivo móvil, capturar automáticamente la medida y el desgaste de la banda de rodadura, generar diagnósticos precisos en segundos y almacenar la información en APPro ERP. Además, envía reportes automáticos a los clientes para recordarles el cambio de neumáticos.",
      btn("Solicitá una demo", DEMO) + btn("Ver planes APPro ERP", "precios.html", "linea"), img("2025/05/mockup-celular-1.png", "ScanPro en el celular")),
 sec('<div class="telefonos">' + img("2026/02/WhatsApp-Image-2026-02-25-at-11.49.04-AM-1.jpeg", "ScanPro en uso") + img("2026/02/WhatsApp-Image-2026-02-25-at-11.49.04-AM.jpeg", "ScanPro en uso") + '</div>', "chica"),
 sec(dos('<div class="stat" style="margin-bottom:16px"><b>5x</b><span>más rápido que el método manual</span></div>' + titulo("Datos que hacen la diferencia", 'Datos que hacen <em>la diferencia</em>', "Este sistema captura datos de neumáticos 5 veces más rápido que el método manual, automatiza completamente el diagnóstico, es compatible con cualquier dispositivo móvil y se integra con APPro ERP para una gestión eficiente de clientes."),
         img("2025/01/tire-tread-3-672x672.png.webp", "Medición de la banda de rodadura")), "gris"),
 sec(dos('<div class="stat" style="margin-bottom:16px"><b>33%</b><span>más ágiles las inspecciones</span></div>' + titulo("Beneficios para tu taller", 'Beneficios <em>para tu taller</em>', "Este sistema agiliza las inspecciones en un 33%, elimina errores manuales con registros digitales, refuerza la confianza del cliente con diagnósticos visuales, impulsa ventas con recomendaciones automáticas y se implementa fácilmente sin equipos costosos.") + botones(btn("Solicitá una demo gratis", DEMO)),
         img("2025/01/tire-scanner-672x672.jpg.webp", "Escáner de neumáticos"), inv=True)),
 sec(dos(titulo("App", 'Ahora disponible <em>en Google Play Store</em>') + play_badge(), '<div class="telefonos">' + "".join(img(f"2026/03/{n}-1-1.png", "Pantalla de ScanPro") for n in [4, 5, 6]) + '</div>'), "azul"),
 sec(titulo("¿Cómo funciona?", '¿Cómo <em>funciona</em>?')
     + grilla([card("1. Escaneo", "El técnico escanea la patente/placa del vehículo y los neumáticos con su celular o tablet.", "2025/01/Grupo-85.png", True),
               card("2. Diagnóstico", "El sistema identifica automáticamente los datos y genera un informe de desgaste.", "2025/01/Grupo-86.png", True),
               card("3. Registro y aviso", "APPro ERP almacena la información y envía notificaciones personalizadas al cliente.", "2025/01/Grupo-87.png", True),
               card("4. Seguimiento", "El centro de servicio puede dar seguimiento a las recomendaciones y generar más ventas a través del envío de mensajes personalizados por email y WhatsApp.", "2025/01/Grupo-88.png", True)])
     + '<div class="grilla g2" style="margin-top:40px">' + yt("cJ9MRgFTXO0", "ScanPro") + yt("oPtc5Lfk5vY", "ScanPro") + '</div>'),
 sec(dos(titulo("Incluido en APPro ERP", 'ScanPro, <em>¡incluido en APPro ERP!</em>') + botones(btn("Ver planes APPro ERP", "precios.html")),
         checks(["Multidispositivo", "Almacenamiento: hasta 10.000 incluidos", "SophIA", "Soporte técnico", "Implementación con tutoriales"])), "gris"),
], "ScanPro: escaneá patente y neumáticos con el celular, diagnosticá el desgaste y avisale al cliente.")

# ===================== ERP =====================
def _erp_card(nombre, claim, soft, soft_l, sop, sop_l, tot, tot_l, impl, feat, rec=False):
    def fila(t, v, l):
        return (f'<div><dt>{t}</dt><dd>{v}' + (f'<small>lista {l}</small>' if l else '') + '</dd></div>')
    return ('<div class="' + ('card erp-plan erp-rec' if rec else 'card erp-plan') + '">'
            + ('<span class="erp-tag">★ Recomendado</span>' if rec else '')
            + f'<p class="rotulo">{nombre}</p><h3>{claim}</h3>'
            + '<dl class="erp-precios">' + fila("Software", soft, soft_l) + fila("Soporte ERP", sop, sop_l)
            + '<div class="erp-total"><dt>Total por mes</dt><dd>' + tot + (f'<small>lista {tot_l}</small>' if tot_l else '') + '</dd></div></dl>'
            + f'<p class="erp-impl">Implementación: <b>{impl}</b></p>'
            + '<p class="erp-feat">' + feat + '</p></div>')



# Bloques Software y Soporte ERP: iguales en todos los países; van debajo de los planes con precios.
ERP_SOFT_SOP = grilla([card("Software", "La tecnología de APPro ERP, siempre actualizada.", extra=checks(["Licencia de APPro ERP", "Infraestructura y hosting", "Desarrollo y actualizaciones", "Mantenimiento técnico", "Seguridad", "Evolución del producto"])),
                       card("Soporte ERP", "BraVo, tu socio tecnológico.", extra=checks(["Soporte y capacitación", "Mantenimiento operativo", "Ejecutivo de cuentas (según plan)", "Consultoría e indicadores", "Optimización de procesos", "Mejora continua"]), cls="oscura")], "g2 erp-partes")

# ---- Planes APPro ERP · Argentina (fuente: presentación comercial APPro ERP Argentina, dic. 2026) ----
SI, NO = '<span class="si" aria-label="Incluido">✓</span>', '<span class="no" aria-label="No incluido">✕</span>'
ERP_COMP = [  # (función, Digital+, Smart, Vision, Corporativo)
 ("Cotizaciones y órdenes de servicio", SI, SI, SI, SI),
 ("Facturación electrónica", SI, SI, SI, SI),
 ("Usuarios ilimitados", SI, SI, SI, SI),
 ("App Taller", SI, SI, SI, SI),
 ("Recordatorios por email y WhatsApp", *[SI + "<small>QR o API oficial de Meta</small>"] * 4),
 ("Inventarios por sucursal y depósito", SI, SI, SI, SI),
 ("Listas de precios", SI, SI, SI, SI),
 ("Soporte técnico por WhatsApp", SI, SI, SI + "<small>Premium + reunión trimestral</small>", SI + "<small>+ consultoría trimestral</small>"),
 ("Mi Garage: historial del vehículo para el cliente", NO, SI, SI, SI),
 ("Cuentas corrientes, cobranzas, cajas y bancos", NO, SI, SI, SI),
 ("Compras y facturas de proveedores leídas con IA", NO, SI, SI, SI),
 ("Reportes gerenciales y exportación a Excel", NO, SI, SI, SI),
 ("Marketing, encuestas y chat con clientes", NO, SI, SI, SI + "<small>+ portal de fidelidad</small>"),
 ("API de integración con otros ERP e IA", NO, SI, SI, SI),
 ("BraVo Boxes Plus", NO, NO, SI, SI),
 ("Automatizaciones y personalizaciones a medida", NO, NO, NO, SI),
]
ERP_NOMBRES = ["ERP Digital+", "ERP Smart", "ERP Vision", "ERP Corporativo"]
def erp_tabla(cols=(0, 1, 2, 3), sin=()):
    """Tabla 'Qué incluye cada plan'. cols: índices de ERP_NOMBRES a mostrar (México no tiene Digital+)."""
    return ('<div class="tabla-scroll" role="region" aria-label="Qué incluye cada plan" tabindex="0"><table class="erp-tabla"><thead><tr><th scope="col">Qué incluye</th>'
            + "".join(f'<th scope="col"{" class=\"rec\"" if ERP_NOMBRES[k] == "ERP Vision" else ""}>{ERP_NOMBRES[k]}</th>' for k in cols) + '</tr></thead><tbody>'
            + "".join(f'<tr><th scope="row">{f}</th>' + "".join(f'<td{" class=\"rec\"" if k == 2 else ""}>{vs[k]}</td>' for k in cols) + '</tr>' for f, *vs in ERP_COMP if f not in sin)
            + '</tbody></table></div>')


ERP_TABLA = erp_tabla()
ERP_PLANES = (
    '<div class="sellos"><span class="chip">Usuarios ilimitados</span><span class="chip">Abono mensual</span><span class="chip">Más de 1 sucursal: ahorro en Soporte ERP</span></div>'
    + '<div class="grilla erp-grilla carrusel" data-contador>'
    + _erp_card("ERP Digital+", "Digitalizá y facturá", "$127.200", "$159.000", "$72.000", "$90.000", "$199.200", "$249.000", "$387.000", "Soporte por WhatsApp, capacitación funcional y mantenimiento operativo.")
    + _erp_card("ERP Smart", "Administrá todo tu negocio", "$299.000", "$373.750", "$200.000", "$250.000", "$499.000", "$623.750", "$1.470.000", "Ejecutivo asignado, consultoría e indicadores, optimización de procesos y mejora continua.")
    + _erp_card("ERP Vision", "Crecé y optimizá", "$399.000", "$498.750", "$300.000", "$375.000", "$699.000", "$873.750", "$2.876.000", "Todo Smart, más soporte prioritario y capacitación personalizada.", rec=True)
    + _erp_card("ERP Corporativo", "Automatizá y transformá", "A cotizar", "", "A cotizar", "", "A cotizar", "", "a cotizar según el alcance", "Todo Vision, más automatizaciones a la medida de tu empresa.")
    + '</div>'
    + ERP_SOFT_SOP
    + '<p class="erp-nota">Usuarios ilimitados en todos los planes. Todos los valores son mensuales, en pesos argentinos y sin IVA. Precios con promoción del 20% sobre el precio de lista, sujetos a condiciones y vigencia comerciales. Implementación en pesos argentinos, sin IVA, sujeta a confirmación comercial y promociones vigentes.</p>'
    + '<h3 class="erp-tabla-t">Qué incluye cada plan: <em>alcance comparado</em></h3>' + ERP_TABLA
    + '<p class="erp-nota">Cada plan incluye todo lo del anterior. ERP Corporativo suma automatizaciones y personalizaciones a la medida de cada empresa, con alcance definido por contrato.</p>'
)


# ---- Planes APPro ERP · México (fuente: presentación comercial APPro ERP México, dic. 2026). Sin Digital+. ----
ERP_PLANES_MX = (
    '<div class="sellos"><span class="chip">Usuarios ilimitados</span><span class="chip">Abono mensual por sucursal</span></div>'
    + '<div class="grilla erp-grilla erp-grilla-3 carrusel" data-contador>'
    + _erp_card("ERP Smart", "Administrá todo tu negocio", "$3,284", "", "$2,000", "", "$5,284", "", "$71,000 pago único", "Soporte ERP con 2 horas de soporte. Ejecutivo asignado, consultoría e indicadores, optimización de procesos y mejora continua.")
    + _erp_card("ERP Vision", "Con contabilidad", "$4,238", "", "$2,000", "", "$6,238", "", "$121,000 pago único", "Soporte ERP con 2 horas de soporte. Todo Smart, más soporte prioritario y capacitación personalizada.", rec=True)
    + _erp_card("ERP Corporativo", "Automatizá y transformá", "A cotizar", "", "A cotizar", "", "A cotizar", "", "a cotizar según el alcance", "Todo Vision, más automatizaciones a la medida de tu empresa.")
    + '</div>'
    + avg_partner()
    + ERP_SOFT_SOP
    + '<p class="erp-nota">Usuarios ilimitados en todos los planes. Todos los valores son mensuales por sucursal, en pesos mexicanos (M$N) más IVA, salvo la implementación, que es un pago único en pesos mexicanos más IVA. La implementación de ERP Vision incluye contabilidad. Personalizaciones o cambios: $1,000 M$N más IVA por hora de desarrollo.</p>'
    + '<p class="erp-nota">A cargo del cliente, una vez por año: servidor Odoo SH (USD 1,000 por año) más USD 12 por usuario de Odoo; se necesitan 2 usuarios por sucursal.</p>'
    + '<h3 class="erp-tabla-t">Qué incluye cada plan: <em>alcance comparado</em></h3>' + erp_tabla((1, 2, 3), sin=("BraVo Boxes Plus",))
    + '<p class="erp-nota">Cada plan incluye todo lo del anterior. ERP Corporativo suma automatizaciones y personalizaciones a la medida de cada empresa, con alcance definido por contrato.</p>'
)


# ---- Planes APPro ERP · Brasil (fuente: presentación comercial APPro ERP Brasil, dic. 2026) ----
# Dos planes: ERP Vision desde R$ 3.900 por mes (incluye hasta 2 sucursales; implementación a cotizar) y ERP Corporativo a cotizar.
# La presentación marca "Impuestos y vigencia a confirmar": no se agrega ninguna leyenda de impuestos.
def _erp_card_br(nombre, claim, mensual, mensual_nota, impl, feat, rec=False):
    return ('<div class="' + ('card erp-plan erp-rec' if rec else 'card erp-plan') + '">'
            + ('<span class="erp-tag">★ Recomendado</span>' if rec else '')
            + f'<p class="rotulo">{nombre}</p><h3>{claim}</h3>'
            + '<dl class="erp-precios"><div class="erp-total"><dt>Mensualidad</dt><dd>' + mensual
            + (f'<span class="erp-mas">{mensual_nota}</span>' if mensual_nota else '') + '</dd></div></dl>'
            + f'<p class="erp-impl">Implementación: <b>{impl}</b></p>'
            + '<p class="erp-feat">' + feat + '</p></div>')
ERP_PLANES_BR = (
    '<div class="sellos"><span class="chip">Usuarios ilimitados</span><span class="chip">Valores en reales (BRL)</span></div>'
    + '<div class="grilla erp-grilla erp-grilla-2 carrusel" data-contador>'
    + _erp_card_br("ERP Vision", "Crecé y optimizá", "desde R$ 3.900", "incluye hasta 2 sucursales", "a cotizar", "Soporte prioritario y por WhatsApp, capacitación personalizada, ejecutivo dedicado, consultoría e indicadores, y mejora continua.", rec=True)
    + _erp_card_br("ERP Corporativo", "Automatizá y transformá", "A cotizar", "", "a cotizar", "Todo Vision, más automatizaciones a la medida de cada empresa.")
    + '</div>'
    + ERP_SOFT_SOP
    + '<p class="erp-nota">Usuarios ilimitados en todos los planes. Mensualidad en reales (BRL). La implementación es un pago único y se cotiza según la operación.</p>'
)


# ---- Planes APPro ERP · Otros países (latam) ----
# Software: precio de Argentina con promoción (ERP_PLANES) en USD, con tipo de cambio Banco Nación 1 USD = 1.550 ARS
# (indicado el 22/12/2026), redondeado al dólar entero: 127.200/1550 = 82,06 -> 82; 299.000/1550 = 192,90 -> 193;
# 399.000/1550 = 257,42 -> 257. Soporte ERP e implementación: a cotizar según el país. Sin BraVo Boxes.
TC_LATAM = 1550
def _usd(ars):
    return f"USD {round(ars / TC_LATAM)}"
ERP_PLANES_LATAM = (
    '<div class="sellos"><span class="chip">Usuarios ilimitados</span><span class="chip">Abono mensual</span><span class="chip">Valores en dólares</span></div>'
    + '<div class="grilla erp-grilla carrusel" data-contador>'
    + _erp_card("ERP Digital+", "Digitalizá y facturá", _usd(127200), "", "A cotizar", "", _usd(127200) + "<span class=\"erp-mas\">+ Soporte ERP a cotizar</span>", "", "a cotizar", "Soporte por WhatsApp, capacitación funcional y mantenimiento operativo.")
    + _erp_card("ERP Smart", "Administrá todo tu negocio", _usd(299000), "", "A cotizar", "", _usd(299000) + "<span class=\"erp-mas\">+ Soporte ERP a cotizar</span>", "", "a cotizar", "Ejecutivo asignado, consultoría e indicadores, optimización de procesos y mejora continua.")
    + _erp_card("ERP Vision", "Crecé y optimizá", _usd(399000), "", "A cotizar", "", _usd(399000) + "<span class=\"erp-mas\">+ Soporte ERP a cotizar</span>", "", "a cotizar", "Todo Smart, más soporte prioritario y capacitación personalizada.", rec=True)
    + _erp_card("ERP Corporativo", "Automatizá y transformá", "A cotizar", "", "A cotizar", "", "A cotizar", "", "a cotizar según el alcance", "Todo Vision, más automatizaciones a la medida de tu empresa.")
    + '</div>'
    + ERP_SOFT_SOP
    + '<p class="erp-nota">Usuarios ilimitados en todos los planes. Software: valores mensuales en dólares estadounidenses, sin impuestos, sujetos a condiciones y vigencia comerciales. Soporte ERP e implementación se cotizan según tu país.</p>'
    + botones(btn("Pedí la cotización para tu país", WA), btn("Solicitá una demo", DEMO, "linea"))
    + '<h3 class="erp-tabla-t">Qué incluye cada plan: <em>alcance comparado</em></h3>' + erp_tabla(sin=("BraVo Boxes Plus",))
    + '<p class="erp-nota">Cada plan incluye todo lo del anterior. ERP Corporativo suma automatizaciones y personalizaciones a la medida de cada empresa, con alcance definido por contrato.</p>'
)

P["appro-erp.html"] = ("APPro ERP", [
 hero("APPro ERP", '<span class="pre">Administrá, operá, vendé y fidelizá</span>desde <em>una sola plataforma</em>',
      "APPro ERP es la solución integral de BraVo Digital Solutions para el posventa automotriz: cuentas corrientes, stock, compras, tesorería e informes, conectados con la recepción del taller y con tus clientes. Más de 12 años de experiencia en el rubro.",
      btn("Solicitá una demo", DEMO) + btn("Ver precios", "precios.html", "linea"), yt_portada("ItEV2EPsJEM", "APPro ERP en acción", "2025/07/conPlay-scaled.png", "APPro ERP en computadora: reproducir video")),
 ERP_FRENTES,
 sec(dos(titulo("Órdenes", 'Todas tus órdenes, <em>de un vistazo</em>', "Cada pedido en una tarjeta: vehículo, cliente, servicios, total y estado, de la orden de servicio a la facturación. Filtrá por estado, vendedor, técnico o fecha, y exportá a Excel.")
         + botones(btn("Solicitá una demo", DEMO)),
         img("img/erp-ordenes-zoom.jpg", "Gestión de órdenes en APPro ERP: cada pedido con su estado, servicios y total")), "gris"),
 sec(dos(titulo("Cotizaciones", 'Cotizaciones con opciones <em>y formas de pago</em>', "Armá varias opciones en la misma cotización, por ejemplo dos marcas de neumáticos, y sumá los servicios una sola vez. APPro ERP calcula el total de cada opción según la forma de pago: tarjeta, cuotas, transferencia o efectivo.")
         + checks(["Bloques de opciones con sus servicios comunes", "Recargos y descuentos por forma de pago, calculados solos", "Se envía al cliente por WhatsApp para que elija"]),
         img("img/tab-cotizaciones.jpg", "Cotización de APPro ERP con una opción, sus servicios y todas las formas de pago"), inv=True)),





 sec(titulo("Un taller conectado de punta a punta", 'Cada área de tu taller, <em>conectada en un solo flujo</em>', centro=True)
     + dos(img("img/areas-taller.jpg", "Administración, patio de trabajo y área comercial conectados en APPro ERP"), '<div class="pila">' + "".join([card("Administración", "Todo el proceso y flujo administrativo del taller, ordenado en un solo lugar."),
               card("Patio de trabajo", "Usá la app en una tablet, sin complicaciones. Documentá la visita con checklist y fotos, y programá las próximas."),
               card("Área comercial", "Armá presupuestos y órdenes de servicio. Potenciá la venta con marketing y WhatsApp.")]) + '</div>')
     + '<p class="bb-centro" style="margin-top:32px">Un solo sistema, un solo flujo: lo que se hace en cada área alimenta a las demás.</p>', "gris"),
 sec(dos(titulo("Desde la app", 'Usá APPro ERP desde la app: <em>mucho más simple</em> para los técnicos', "Una app para tu celular o tablet con los pasos que el técnico necesita, sin cargas dobles.")
         + checks(["Ingresás la patente y APPro ERP completa los datos del vehículo", "Checklist simple, con fotos, videos y audios", "El cliente firma y el técnico también"])
         + botones(btn("Solicitá una demo", DEMO)),
         img("img/app-patente.jpg", "App de APPro ERP: nueva orden por patente y alta del vehículo"))),
 sec(dos(titulo("Novedad · cotización", 'Del presupuesto a la venta: <em>sabé qué se vende y por qué no</em>', "Presupuestos rápidos, claros y profesionales. Tu cliente los recibe por WhatsApp con la opción, sus servicios y todas las formas de pago.")
         + checks(["Productos y servicios en un solo presupuesto", "Del presupuesto a la orden de servicio en un clic", "Presupuestado vs. vendido: medimos la conversión", "Sabé qué se vende para potenciarlo y enfocá el esfuerzo en lo que no se vende"]),
         '<div class="conv-demo" data-r="escala"><span style="--k:0">Presupuestado</span><i style="--k:1">→</i><span style="--k:2">Vendido</span><i style="--k:3">→</i><span style="--k:4">% de venta</span></div>'), "gris"),
 CHECK_DIF,
 sec(titulo("Para redes y mayoristas", 'Todo conectado, <em>cada cliente con su precio</em>', centro=True)
     + grilla([card("Redes de talleres", image="img/red-talleres.jpg", contain=True, text="De un taller a una red: casa central con la visión de toda la red, sucursales que operan sobre la misma plataforma y depósitos con mercadería en movimiento. Stock, facturación y rentabilidad en una sola pantalla."),
               card("Revendedores mayoristas", image="img/mayoristas.jpg", contain=True, text="Cada cliente con su lista de precios, descuentos y condiciones. Consulta el stock en tiempo real antes de pedir, y el pedido entra solo y descuenta de tu stock.")], "g2")),
 sec(titulo("Módulos comerciales y financieros", 'Ventas, compras y tesorería <em>en el mismo sistema</em>', centro=True)
     + grilla([linea("Cuenta corriente", "Extracto con saldo, cuotas y vencimientos, compensación y antigüedad de deuda."),
               linea("Cobranzas y recibos", "Efectivo, transferencias y cheques, retenciones, imputación parcial y agenda de cobranza."),
               linea("Pedidos y remitos", "Reserva de stock antes de facturar, entregas parciales y control de facturado contra entregado."),
               linea("Precios", "Listas con vigencia, por cliente y por volumen, con consulta explicada."),
               linea("Compras con IA", "Lectura de facturas por foto o PDF, órdenes de compra, aprobación y recepción."),
               linea("Inventario y tesorería", "Stock valorizado, kardex y toma. Cajas, bancos y conciliación.")], "g3")),
 sec(titulo("Gestión y control", 'Informes, auditoría e integración <em>para dirigir el negocio</em>', centro=True)
     + grilla([card("Informes y permisos", "Ventas, deudores, antigüedad, retenciones y Libro IVA. Tabla dinámica con 21 dimensiones y 9 medidas. Permisos por módulo: 15 módulos y 3 niveles de acceso."),
               card("Auditable", "Nada se borra: las correcciones son anulaciones con su motivo. Los saldos son la suma de los movimientos. 19 parámetros configurables sin programar."),
               card("Integración y flexibilidad", "API abierta con más de 20 sistemas ERP ya conectados. Una sola versión: todas las instancias reciben las mejoras. Desarrollo a medida con alcance y plazo cotizados.")], "g3"), "gris"),
 ERP_FIDEL,
 ERP_PORTALES,




 ERP_SOPHIA,
 sec(titulo("Tecnología y datos", 'Tu información, <em>en infraestructura de primer nivel</em>', centro=True)
     + grilla([card("Alojada en AWS", "Los datos de tu negocio viven en la nube de Amazon Web Services."),
               card("Componentes de primer nivel", "APPro ERP se apoya en proveedores reconocidos para cada función."),
               card("Hosting incluido en el abono", "Bases de datos, certificados de seguridad y monitoreo de caídas, sin costo adicional.")], "g3")
     + '<p class="rotulo" style="margin:40px 0 14px;text-align:center">Proveedores con los que trabajamos</p>' + PROV, "gris"),
 sec(titulo("Planes", 'Qué incluye <em>cada plan</em>', centro=True) + ERP_TABLA
     + '<p class="erp-nota">Cada plan incluye todo lo del anterior. ERP Corporativo suma automatizaciones y personalizaciones a la medida de cada empresa, con alcance definido por contrato.</p>'
     + '<div class="botones" style="justify-content:center;margin-top:24px">' + btn("Ver precios", "precios.html") + '</div>', "gris", id_="planes"),
 ERP_ACOMP,
 sec(titulo("Próximo paso", 'Llevemos tu centro de servicios <em>al siguiente nivel</em>', "Agendemos una demostración de APPro ERP con tus propios procesos.", centro=True)
     + botones(btn("Solicitá una demo", DEMO), btn("Consultá por WhatsApp", WA, "linea")), "gris"),
], "APPro ERP: facturación, stock, cuentas corrientes, compras y posventa en un solo sistema para centros de servicio automotriz. Pedí una demo.")


# ===================== SOPHIA =====================
sop = [("Datos del cliente", "Detecta y carga datos del cliente con una sola imagen."), ("Datos del vehículo", "Detecta y carga datos del vehículo con una sola imagen."), ("Consultas del rubro", "Responde consultas específicas del rubro automotriz."),
       ("Mantenimiento", "Da recomendaciones de mantenimiento según el fabricante."), ("Fallas mecánicas", "Detecta fallas mecánicas con una sola imagen y las carga al checklist digital."), ("Marketing directo", "Redacta campañas de marketing directo según la segmentación y la promoción.")]
P["sophia.html"] = ("SophIA – IA automotriz", [
 hero("SophIA BraVo · IA automotriz", '<span class="pre">Descubrí nuestra asistente de</span><em>inteligencia artificial</em>',
      "Optimizá procesos, detectá problemas, respondé dudas y potenciá tu negocio con inteligencia artificial.",
      btn("Solicitá una demo gratis", DEMO) + btn("Consultá más información", WA, "linea"), mp4("2025/08/Diseno-sin-titulo-12.mp4")),
 sec(titulo("¿Cómo puede ayudarte SophIA?", '¿Cómo puede <em>ayudarte</em> SophIA?')
     + grilla([card(t, d, f"2025/08/INTELIGENCIA-ARTIFICIAL-{i + 4}.png") for i, (t, d) in enumerate(sop)], "g3"), "gris"),
 sec(dos(titulo("APPro IA", 'Descubrí más sobre <em>APPro IA</em>') + botones(btn("Solicitá una demo gratis", DEMO), btn("Consultá más información", WA, "linea")), yt("VGd3gB-fGHM", "SophIA en APPro ERP"))),
], "SophIA: la asistente de inteligencia artificial de APPro ERP, experta en posventa automotriz.")
