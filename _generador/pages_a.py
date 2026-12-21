from lib2 import *

P = {}

# ===================== HOME =====================
PROV = '<ul class="proveedores">' + "".join(f"<li>{x}</li>" for x in ["AWS", "Microsoft", "Odoo", "MailChimp", "Meta", "Anyline", "Claude"]) + '</ul>'
feat = [
 ("Inspecciones digitales", "Realizá inspecciones detalladas y emití informes rápidamente.", "2025/06/pantalla-004.png"),
 ("Reportes", "Revisá informes en tiempo real del funcionamiento total de tu centro de servicios.", "2025/06/pantalla-005.png"),
 ("Gestión administrativa", "Emití facturas y controlá tu stock disponible con APPro ERP.", "2025/06/pantalla-006.png"),
 ("Escáner de neumáticos", "Escaneá y diagnosticá el estado de los neumáticos con informes rápidos con ScanPro.", "2026/03/grafica-google-app-1024-x-500-px-3.png"),
 ("Oportunidad de venta", "Hacé el seguimiento comercial de manera automática con nuestro módulo de marketing, BMP.", "2025/06/pantalla-008.png"),
 ("Cuentas corrientes, compras y tesorería", "Cobranzas, compras con facturas leídas por IA, inventario valorizado, cajas y bancos, con APPro ERP.", "2025/09/Captura-de-pantalla-2025-09-10-163442.png"),
 ("Gestión de agenda", "Gestioná fácilmente los tiempos de tu agenda y optimizá el tiempo de tu equipo.", "2025/06/pantalla-001.png"),
 ("Cotización a un clic", "Realizá presupuestos en minutos, de manera automática, con todos los métodos de pago.", "2025/06/pantalla-002.png"),
 ("Orden de servicio", "Creá órdenes de trabajo y añadí notas y servicios con un solo clic.", "2025/06/pantalla-003-1.png"),
 ("Encuestas de satisfacción", "Conocé la opinión de tus clientes.", "2026/03/encuestas-foto.png"),
 ("Asistente de IA personalizable", "Personalizá tu propio asistente de inteligencia artificial.", "2026/03/assitente-ia.png"),
 ("Power BI en APPro", "Visualizá y analizá en tiempo real los datos de tu taller para tomar decisiones más inteligentes.", "2026/03/power-bi.png"),
 ("Portal de proveedores", "Incluí a tus proveedores dentro de nuestro portal.", "2026/03/grafica-google-app-1024-x-500-px-4.png"),
 ("Plan de fidelidad", "APPro te permite premiar y retener clientes, incentivando su regreso con beneficios y seguimiento personalizado.", "2026/03/WhatsApp-Image-2026-03-31-at-12.32.40-PM.jpeg"),
 ("Chat de WhatsApp en APPro", "Centralizá la comunicación con tus clientes: respondé, enviá información y hacé seguimiento desde un solo lugar.", "2026/03/WhatsApp-Image-2026-03-19-at-12.07.44-PM.jpeg"),
]
BP = '<div class="barra-pasos" aria-hidden="true"><i></i><i></i><i></i><i></i></div>'
PROCESO = f'''<section class="sec gris proceso" aria-labelledby="proc-t"><div class="wrap">
<div>{titulo("Cómo funciona", 'Del ingreso al <em>próximo turno</em>', "Así trabaja un centro de servicios con APPro, de la recepción del vehículo al recordatorio del próximo servicio.").replace('<h2 class="display">', '<h2 class="display" id="proc-t">')}
<div class="pista">
<div class="paso"><b>1</b><h3>Recepción</h3><p>Buscás la patente, elegís el cliente y abrís la orden de servicio en segundos, desde la web o el celular.</p></div>
<div class="paso"><b>2</b><h3>Inspección</h3><p>Checklist digital con fotos: cada punto queda en OK, preventivo o cambio, con el próximo servicio por kilómetros o fecha.</p></div>
<div class="paso"><b>3</b><h3>Cotización</h3><p>Opciones de productos y servicios con el precio de cada forma de pago. El cliente aprueba y firma desde su celular.</p></div>
<div class="paso"><b>4</b><h3>Seguimiento</h3><p>La cotización y el informe salen por WhatsApp, y APPro avisa solo cuando toca volver al taller.</p></div>
</div></div>
<div class="telefono-wrap"><div class="telefono" data-step="0" role="img" aria-label="Ejemplo en la app de APPro: una orden de servicio que pasa por recepción, inspección, cotización y seguimiento">
<div class="pantalla"><div class="app-top"><img src="{LOGO}" alt=""><span>Centro de servicio demo<small>Nueva orden</small></span></div>
<div class="vista v0 on"><h4>Recepción</h4><span class="sub">Paso 1 de 4</span>{BP}<div class="campo">🔍 <span class="tipeo">AB 123 CD</span></div><div class="ficha"><div>Vehículo<b>Toyota Corolla</b>2022</div><div>Cliente<b>Cliente demo</b>Particular</div></div><div class="item">Orden de servicio <span class="est ok">Abierta</span></div></div>
<div class="vista v1"><h4>Inspección</h4><span class="sub">Paso 2 de 4</span>{BP}<div class="item">Frenos <span class="est ok">OK</span></div><div class="item">Neumáticos delanteros <span class="est pv">Preventivo</span></div><div class="item">Amortiguadores <span class="est ca">Cambio</span></div><div class="alerta"><i>km</i>Próximo servicio: 10.000 km</div></div>
<div class="vista v2"><h4>Cotización</h4><span class="sub">Paso 3 de 4</span>{BP}<div class="item">Amortiguadores x2 <span>$ 180.000</span></div><div class="item">Alineación y balanceo <span>$ 35.000</span></div><div class="item">Efectivo <span class="est ok">-10%</span></div><div class="total">Total con efectivo<b>$ 193.500</b>o 3 cuotas de $ 71.700</div></div>
<div class="vista v3"><h4>Seguimiento</h4><span class="sub">Paso 4 de 4</span>{BP}<div class="chat">Hola 👋 Tu cotización está lista. Podés aprobarla y firmarla desde este link.</div><div class="chat yo">¡Aprobada! Paso mañana a las 9.</div><div class="chat">Perfecto, te esperamos ✅</div><div class="alerta"><i>!</i>Recordatorio programado: próximo service</div></div>
</div></div></div>
</div></section>'''
LOGOS = ["2023/09/logo_00%02d_Capa-%d.jpg" % (n, n + 1) for n in [12, 11, 10, 9, 7, 2, 1, 0, 24, 23, 21, 20, 19, 18, 17, 16, 15]]
home = [
 hero("", '<span class="pre">Gestión inteligente para</span>centros de servicio <em>automotriz</em>',
      "APPro es una plataforma integral para centros de servicio que permite a propietarios, gerentes y técnicos gestionar todas sus operaciones desde un solo lugar, optimizando procesos, mejorando la productividad y facilitando la administración comercial con herramientas avanzadas y fáciles de usar.",
      btn("Solicitá una demo", DEMO) + btn("Consultá por WhatsApp", WA, "linea"),
      img("2025/07/conPlay-scaled.png", "APPro en computadora y celular")),
 '<div class="franja"><div class="wrap"><p class="rotulo">Trabajamos con</p>' + PROV + '</div></div>',
 sec(grilla([stat("+12", "Años de experiencia vertical"), stat("+800", "Centros de servicio operando"), stat("9", "Países de América Latina y España"),
             stat("+30%", "Incremento de ticket promedio"), stat("+2M", "Órdenes de servicio generadas"), stat("+1,3M", "Clientes creados")], "g3"), "chica"),
 sec(dos(titulo("SophIA BraVo", 'Tu asistente IA <em>experta en posventa</em> automotriz', "Con solo una imagen, SophIA completa datos en APPro como patente, marca, modelo o VIN. También interpreta recomendaciones de mantenimiento, detecta el estado de autopartes usadas para el checklist, segmenta clientes y crea contenido para campañas de marketing directo. Y lo mejor: esto recién empieza.") + botones(btn("Ver más", "sophia.html", "linea")),
         img("2026/11/image-8.webp", "SophIA, la asistente de inteligencia artificial de APPro")), "gris"),
 sec(dos(titulo("ScanPro", 'El escáner de neumáticos <em>más tecnológico</em> de la industria', "Escaneá los neumáticos con un dispositivo móvil en minutos, emití informes detallados del estado de los neumáticos y enviá el resultado a tus clientes por WhatsApp.") + botones(btn("Ver más", "scanpro.html", "linea")),
         img("2025/06/mockup-appro-02-980x559.jpg", "ScanPro en APPro"), inv=True)),
 sec(titulo("Casos de éxito", 'Miles de centros de servicio <em>confían en APPro</em>', centro=True)
     + dos('<div class="card sombra" style="padding:32px"><p class="rotulo">Testimonio</p><h3 class="cond" style="font-size:2rem;margin:8px 0">Marsili aumentó sus ventas con mensajes de WhatsApp</h3><p>Descubrí cómo Marsili logró potenciar sus ventas al conectar estratégicamente con sus clientes a través de WhatsApp durante fechas comerciales importantes. Una estrategia sencilla, efectiva y escalable.</p>' + botones(btn("Ver testimonio", "casos-de-exito.html")) + '</div>', yt("sUBCGhfJHWw", "Caso Marsili")), "gris"),
 sec(titulo("Desde el comienzo", 'Prepará tu centro de servicios <em>para el éxito</em>')
     + grilla([linea("Atención en el centro de servicios", "Visualizá y organizá las tareas del centro de servicio con el mejor CRM automotriz."),
               linea("Reportes", "Reportes automáticos sobre tu negocio. Visualizá la información en tiempo real para tomar mejores decisiones."),
               linea("Facturación, cobranzas, compras y tesorería", "Todo en un mismo lugar, en APPro ERP."),
               linea("Preventa y prospección", "Registrá la información de tus clientes en minutos y ofrecele un seguimiento comercial."),
               linea("Posventa", "Los clientes particulares o flotas podrán acceder al historial de mantenimiento de sus vehículos.")], "carrusel")),
 PROCESO,
 sec(dos(titulo("App APPro", 'Ahora disponible <em>en Play Store</em>', "Órdenes, checklist, escaneo de neumáticos, firma y multimedia desde el celular del técnico.") + botones(btn("Descargá ahora", PLAY)),
         img("2026/12/appro-webinar-app-celulares.webp", "App de APPro en el celular"))
     + '<div class="telefonos carrusel angosto" style="margin-top:40px">' + "".join(img(f"2026/03/{n}-1.png", "Pantalla de la app APPro") for n in [4, 5, 6, 1, 2, 3]) + '</div>', "gris"),
 sec(titulo("Funcionalidades", 'Optimizá todos los aspectos de tu centro <em>con una solución poderosa</em>')
     + grilla([card(t, d, i) for t, d, i in feat], "g3 carrusel")),
 sec(titulo("Para quién", 'Una solución diseñada para <em>todo tipo de talleres</em>')
     + grilla([card("Lubricentros", "Hacé inspecciones en minutos, creá órdenes de servicio y avisale a tus clientes cuándo tienen que regresar.", "2025/06/Diseno-sin-titulo-2.png"),
               card("Talleres mecánicos", "Creá historiales de vehículo y chequeos digitales integrales, y enviá recordatorios automáticos a tus clientes.", "2025/06/Diseno-sin-titulo-3.png"),
               card("Concesionarias", "Registrá a tus clientes, ofrecé descuentos exclusivos a tu base de datos y hacé seguimiento comercial de manera automática.", "2025/06/Diseno-sin-titulo-4.png"),
               card("Tiendas de llantas y neumáticos", "Escaneá los neumáticos de tus clientes para revisar el estado, emití informes detallados y alertas cuando tengan que hacer el cambio.", "2025/06/Diseno-sin-titulo-1.png")], "carrusel"), "gris"),
 sec(titulo("Confían en nosotros", 'Centros de servicio <em>en toda la región</em>', centro=True)
     + '<div class="marcas carrusel" data-sin-puntos>' + "".join(img(l, "Logo de cliente") for l in LOGOS) + '</div>'
     + '<p class="rotulo" style="margin:40px 0 14px;text-align:center">Clientes corporativos</p>'
     + '<ul class="proveedores">' + "".join(f"<li>{x}</li>" for x in ["Michelin", "Bridgestone", "Bosch Service", "Nexen", "Cooper Tires"]) + '</ul>'),
]
P["index.html"] = ("APPro de BraVo · Gestión inteligente para centros de servicio automotriz", home, "APPro es una plataforma integral para centros de servicio automotriz: órdenes, cotizaciones, checklist, marketing y ERP en un solo lugar.")

# ===================== APPRO =====================
P["appro.html"] = ("APPro – CRM para centros de servicio", [
 hero("APPro IA 2.6", '<span class="pre">Gestioná tu taller automotriz</span>de manera <em>inteligente</em>',
      "Digitalizá y optimizá tu centro de servicios con uno de los sistemas más efectivos de la industria automotriz.",
      btn("Solicitá una demo", DEMO) + btn("Consultá por WhatsApp", WA, "linea"), img("2025/08/Diseno-sin-titulo-1.gif", "APPro en acción")),
 sec(grilla([linea("Clientes y vehículos", "Gestioná la información de tus clientes y sus vehículos en el mismo lugar."),
             linea("Checklist con SophIA", "Realizá un checklist digital de manera rápida y efectiva con ayuda de SophIA, nuestra asistente de inteligencia artificial."),
             linea("Recordatorios automáticos", "Automatizá procesos dentro de tu taller y enviá recordatorios automáticos a tus clientes para que sepan cuándo deben regresar.")]), "chica"),
 sec(dos(titulo("Del ingreso a la firma", 'Poné la patente y <em>se completan solos los datos del cliente</em>') +
         checks(["Registrá la información de tu cliente y su vehículo con inteligencia artificial.", "Realizá un checklist digital completo con la medición de neumáticos desde cualquier dispositivo móvil.", "Cotizá de manera automática con todos tus métodos de pago.", "Firmá de manera digital las cotizaciones emitidas."]) + '<div class="botones" style="margin-top:24px">' + btn("Solicitá más información", DEMO) + '</div>',
         img("2025/08/INTELIGENCIA-ARTIFICIAL-1.gif", "SophIA en APPro")), "gris"),
 sec('<div class="telefonos carrusel angosto">' + "".join(img(f"img/{n}.jpg", a) for n, a in [("app-nueva-orden", "Nueva orden por patente"), ("app-checklist", "Checklist de inspección"), ("app-acciones", "Acciones de la orden"), ("app-firma", "Firma de conformidad")]) + '</div>'
     + '<div class="dos" style="margin-top:56px"><div>' + img("img/cotizacion-formas-pago.jpg", "Cotización con precios por forma de pago", style="border-radius:12px;box-shadow:var(--sombra)") + '</div><div>' + img("img/precios-por-pago.jpg", "Precios por forma de pago", style="border-radius:12px;box-shadow:var(--sombra)") + '</div></div>'),
 sec(dos(titulo("Retorno", 'APPro te permite medir <em>el retorno</em> sobre la inversión publicitaria', "Con BMP medí tus campañas de Google, Meta y WhatsApp, y aumentá el ticket promedio y las cotizaciones con la herramienta de inspección más eficiente del mercado."),
         img("2025/09/APPro-SEP25-Original.pptx.png", "Reporte de retorno en APPro")), "azul"),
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
 sec(dos(titulo("Video", 'Conocé más sobre <em>APPro IA 2.6</em>') + botones(btn("Solicitá más información", DEMO)), yt("JvsWRG2dGlY", "APPro IA 2.6"))),
], "Gestioná tu taller automotriz de manera inteligente con APPro IA 2.6.")

# ===================== BMP =====================
P["bmp.html"] = ("BMP – Bravo Marketing Platform", [
 hero("BMP · Bravo Marketing Platform", '<span class="pre">Automatización inteligente</span>para fidelizar, <em>comunicar y crecer</em>',
      "El módulo de marketing directo de APPro, impulsado por IA, que conecta de forma proactiva con tus clientes mediante recordatorios automáticos, campañas personalizadas y segmentación avanzada. Todo desde un solo lugar, con integración a WhatsApp y email.",
      btn("Solicitá una demo", DEMO) + btn("Consultá por WhatsApp", WA, "linea"), img("2023/09/mockup-01.png", "BMP en APPro")),
 sec(titulo(None, 'Medí el retorno de las campañas y comunicaciones <em>enviadas a tus clientes</em>', "Vos tenés la opción de definir qué alertas querés que se envíen por WhatsApp y cuáles por mail.", centro=True), "azul"),
 sec(grilla([f'<div class="linea-top"><h3>Qué es BMP</h3><p>BMP (Bravo Marketing Platform) es la solución diseñada para transformar la experiencia posventa mediante comunicaciones oportunas, relevantes y automatizadas. Desde mantenimientos preventivos hasta promociones exclusivas, BMP permite generar alertas y recordatorios que fortalecen la relación con tus clientes, sin intervención manual.</p></div>',
             f'<div class="linea-top"><h3>Con SophIA BraVo</h3><p>Gracias a la inteligencia de SophIA BraVo, podés segmentar tu base de datos con simples instrucciones, generar contenido estratégico y ejecutar campañas multicanal de forma ágil y efectiva. Todo esto en sincronía con la información operativa de APPro, garantizando una gestión integral de marketing desde el primer contacto hasta la recompra.</p></div>'], "g2")),
 sec(titulo("Funcionalidades clave", 'Funcionalidades clave <em>de BMP</em>')
     + grilla([card_num("01", "Alertas automáticas personalizadas", "Comunicación proactiva con tus clientes sobre mantenimientos, vencimientos, inspecciones y más. Totalmente automatizado desde APPro."),
               card_num("02", "Campañas segmentadas de alto impacto", "Llegá al público correcto en el momento ideal. Segmentá tu base por historial, tipo de vehículo, frecuencia de visita y más."),
               card_num("03", "Asistencia con IA por SophIA BraVo", "Generá contenido profesional con simples instrucciones. Desde textos promocionales hasta mensajes listos para enviar por WhatsApp."),
               card_num("04", "Canales integrados: WhatsApp y email", "Enviá mensajes directamente desde BMP utilizando los canales que tus clientes ya usan. Sin salir del ecosistema APPro.", True)], "g2"), "gris"),
 sec(dos(titulo("Video", 'BMP <em>en acción</em>') + botones(btn("Solicitá una demo", DEMO), btn("Ver tutoriales", "videos-tutoriales.html", "linea")), yt("SdC6oZGh7BM", "BMP"))),
], "BMP: el módulo de marketing directo de APPro, con IA, recordatorios automáticos y campañas por WhatsApp y email.")

# ===================== SCANPRO =====================
P["scanpro.html"] = ("ScanPro – Escáner de neumáticos", [
 hero("Herramienta que impulsa tus ventas", '<span class="pre">ScanPro te permite</span>escanear neumáticos <em>en segundos</em>',
      "Este sistema permite escanear la patente y los neumáticos con un dispositivo móvil, capturar automáticamente la medida y el desgaste de la banda de rodadura, generar diagnósticos precisos en segundos y almacenar la información en APPro. Además, envía reportes automáticos a los clientes para recordarles el cambio de neumáticos.",
      btn("Solicitá una demo", DEMO) + btn("Ver planes APPro", "precios.html", "linea"), img("2025/05/mockup-celular-1.png", "ScanPro en el celular")),
 sec('<div class="telefonos">' + img("2026/02/WhatsApp-Image-2026-02-25-at-11.49.04-AM-1.jpeg", "ScanPro en uso") + img("2026/02/WhatsApp-Image-2026-02-25-at-11.49.04-AM.jpeg", "ScanPro en uso") + '</div>', "chica"),
 sec(dos('<div class="stat" style="margin-bottom:16px"><b>5x</b><span>más rápido que el método manual</span></div>' + titulo("Datos que hacen la diferencia", 'Datos que hacen <em>la diferencia</em>', "Este sistema captura datos de neumáticos 5 veces más rápido que el método manual, automatiza completamente el diagnóstico, es compatible con cualquier dispositivo móvil y se integra con APPro para una gestión eficiente de clientes."),
         img("2025/01/tire-tread-3-672x672.png.webp", "Medición de la banda de rodadura")), "gris"),
 sec(dos('<div class="stat" style="margin-bottom:16px"><b>33%</b><span>más ágiles las inspecciones</span></div>' + titulo("Beneficios para tu taller", 'Beneficios <em>para tu taller</em>', "Este sistema agiliza las inspecciones en un 33%, elimina errores manuales con registros digitales, refuerza la confianza del cliente con diagnósticos visuales, impulsa ventas con recomendaciones automáticas y se implementa fácilmente sin equipos costosos.") + botones(btn("Solicitá una demo gratis", DEMO)),
         img("2025/01/tire-scanner-672x672.jpg.webp", "Escáner de neumáticos"), inv=True)),
 sec(dos(titulo("App", 'Ahora disponible <em>en Google Play Store</em>') + botones(btn("Descargá ahora", PLAY)), '<div class="telefonos">' + "".join(img(f"2026/03/{n}-1-1.png", "Pantalla de ScanPro") for n in [4, 5, 6]) + '</div>'), "azul"),
 sec(titulo("¿Cómo funciona?", '¿Cómo <em>funciona</em>?')
     + grilla([card("1. Escaneo", "El técnico escanea la patente/placa del vehículo y los neumáticos con su celular o tablet.", "2025/01/Grupo-85.png", True),
               card("2. Diagnóstico", "El sistema identifica automáticamente los datos y genera un informe de desgaste.", "2025/01/Grupo-86.png", True),
               card("3. Registro y aviso", "APPro almacena la información y envía notificaciones personalizadas al cliente.", "2025/01/Grupo-87.png", True),
               card("4. Seguimiento", "El centro de servicio puede dar seguimiento a las recomendaciones y generar más ventas a través del envío de mensajes personalizados por email y WhatsApp.", "2025/01/Grupo-88.png", True)])
     + '<div class="grilla g2" style="margin-top:40px">' + yt("cJ9MRgFTXO0", "ScanPro") + yt("oPtc5Lfk5vY", "ScanPro") + '</div>'),
 sec(dos(titulo("Incluido en APPro", 'ScanPro, <em>¡incluido en APPro!</em>') + botones(btn("Ver planes APPro", "precios.html")),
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
ERP_TABLA = ('<div class="tabla-scroll" role="region" aria-label="Qué incluye cada plan" tabindex="0"><table class="erp-tabla"><thead><tr><th scope="col">Qué incluye</th>'
             + "".join(f'<th scope="col"{" class=\"rec\"" if n == "ERP Vision" else ""}>{n}</th>' for n in ERP_NOMBRES) + '</tr></thead><tbody>'
             + "".join(f'<tr><th scope="row">{f}</th>' + "".join(f'<td{" class=\"rec\"" if k == 2 else ""}>{v}</td>' for k, v in enumerate(vs)) + '</tr>' for f, *vs in ERP_COMP)
             + '</tbody></table></div>')
ERP_PLANES = (
    '<div class="sellos"><span class="chip">Usuarios ilimitados</span><span class="chip">Abono mensual</span><span class="chip">Más de 1 sucursal: ahorro en Soporte ERP</span></div>'
    + grilla([card("Software", "La tecnología de APPro ERP, siempre actualizada.", extra=checks(["Licencia de APPro ERP", "Infraestructura y hosting", "Desarrollo y actualizaciones", "Mantenimiento técnico", "Seguridad", "Evolución del producto"])),
              card("Soporte ERP", "Soporte y mantenimiento: BraVo como socio tecnológico.", extra=checks(["Soporte y capacitación", "Mantenimiento operativo", "Ejecutivo de cuentas", "Consultoría e indicadores", "Optimización de procesos", "Mejora continua"]), cls="oscura")], "g2 erp-partes")
    + '<div class="grilla erp-grilla carrusel" data-contador>'
    + _erp_card("ERP Digital+", "Digitalizá y facturá", "$127.200", "$159.000", "$72.000", "$90.000", "$199.200", "$249.000", "$387.000", "Soporte por WhatsApp, capacitación funcional y mantenimiento operativo.")
    + _erp_card("ERP Smart", "Administrá todo tu negocio", "$299.000", "$373.750", "$200.000", "$250.000", "$499.000", "$623.750", "$1.470.000", "Ejecutivo asignado, consultoría e indicadores, optimización de procesos y mejora continua.")
    + _erp_card("ERP Vision", "Crecé y optimizá", "$399.000", "$498.750", "$300.000", "$375.000", "$699.000", "$873.750", "$2.876.000", "Todo Smart, más soporte prioritario y capacitación personalizada.", rec=True)
    + _erp_card("ERP Corporativo", "Automatizá y transformá", "A cotizar", "", "A cotizar", "", "A cotizar", "", "a cotizar según el alcance", "Todo Vision, más automatizaciones a la medida de tu empresa.")
    + '</div>'
    + '<p class="erp-nota">Usuarios ilimitados en todos los planes. Todos los valores son mensuales, en pesos argentinos y sin IVA. Precios con promoción del 20% sobre el precio de lista, sujetos a condiciones y vigencia comerciales. Implementación en pesos argentinos, sin IVA, sujeta a confirmación comercial y promociones vigentes.</p>'
    + '<h3 class="erp-tabla-t">Qué incluye cada plan: <em>alcance comparado</em></h3>' + ERP_TABLA
    + '<p class="erp-nota">Cada plan incluye todo lo del anterior. ERP Corporativo suma automatizaciones y personalizaciones a la medida de cada empresa, con alcance definido por contrato.</p>'
)

P["appro-erp.html"] = ("APPro ERP", [
 hero("APPro ERP", '<span class="pre">Administrá, operá, vendé y fidelizá</span>desde <em>una sola plataforma</em>',
      "APPro ERP es la solución integral de BraVo Digital Solutions para el posventa automotriz: cuentas corrientes, stock, compras, tesorería e informes, conectados con la recepción del taller y con tus clientes. Más de 12 años de experiencia en el rubro.",
      btn("Solicitá una demo", DEMO) + btn("Ver precios", "precios.html", "linea"), mp4("2025/07/VID-20250730-WA0061.mp4")),
 sec(grilla([stat("+12", "Años de experiencia vertical"), stat("+800", "Centros de servicio operando"), stat("9", "Países de América Latina y España"),
             stat("+30%", "Incremento de ticket promedio"), stat("+2M", "Órdenes de servicio generadas"), stat("+1,3M", "Clientes creados")], "g3"), "chica"),
 sec('<p class="recomendado">Recomendado y desarrollado especialmente para <b>gomerías, lubricentros, talleres mecánicos y redes multisucursal</b>.</p>', "chica"),
 sec(dos(titulo("¿Qué es APPro ERP?", 'Un ERP pensado <em>desde el mostrador hasta el balance</em>', "Una misma plataforma conoce a tu cliente y a su vehículo, y cubre todas las necesidades del negocio de posventa. Lo que pasa en el taller alimenta a la administración, y lo que se factura alimenta el CRM.")
         + checks(["Checklist vehicular con IA", "Scanner de neumáticos", "Historial por vehículo y patente", "Recordatorios de retorno y fidelización", "Cotización con stock en el mostrador", "Cuentas corrientes, cobranzas y tesorería", "Compras con lectura de facturas por IA", "Inventario valorizado e informes impositivos"]),
         '<div class="erp-orbita" data-r="escala" aria-hidden="true"><div class="erp-anillo"></div>'
         '<div class="erp-centro"><b>APPro</b><span>ERP</span></div>'
         '<span class="erp-sat s1">01 · Taller y patio</span><span class="erp-sat s2">02 · CRM y fidelización</span>'
         '<span class="erp-sat s3">03 · Ventas y cobranzas</span><span class="erp-sat s4">04 · Compras y finanzas</span></div>'), "gris"),
 sec(titulo("Toda la operación en una plataforma", 'Cuatro frentes del negocio, <em>un solo ecosistema</em>', centro=True)
     + '<div class="erp-frentes" data-r="sube">' + grilla([card("01 · Taller y patio", "Ingreso, cotización, órdenes de servicio, checklist con IA, scanner de neumáticos y agenda."),
               card("02 · CRM y fidelización", "WhatsApp oficial de Meta, campañas, encuestas NPS, Mi Garage y programa de recompensas."),
               card("03 · Ventas y cobranzas", "Cuenta corriente, recibos, cheques, remitos, pedidos y precios por lista."),
               card("04 · Compras y finanzas", "Carga de facturas con IA, órdenes de compra, pagos, inventario valorizado y tesorería.")]) + '</div>'
     + '<p class="bb-centro" style="margin-top:32px">SophIA, la inteligencia artificial de APPro, atraviesa los cuatro frentes.</p>'),
 sec(titulo("Un taller conectado de punta a punta", 'Cada área de tu taller, <em>conectada en un solo flujo</em>', centro=True)
     + grilla([card("Administración", "Todo el proceso y flujo administrativo del taller, ordenado en un solo lugar."),
               card("Patio de trabajo", "Usá la app en una tablet, sin complicaciones. Documentá la visita con checklist y fotos, y programá las próximas."),
               card("Área comercial", "Armá presupuestos y órdenes de servicio. Potenciá la venta con marketing y WhatsApp.")])
     + '<p class="bb-centro" style="margin-top:32px">Un solo sistema, un solo flujo: lo que se hace en cada área alimenta a las demás.</p>', "gris"),
 sec(dos(titulo("Desde la app", 'Usá APPro desde la app: <em>mucho más simple</em> para los técnicos', "Una app para tu celular o tablet con los pasos que el técnico necesita, sin cargas dobles.")
         + checks(["Ingresás la patente y APPro completa los datos del vehículo", "Checklist simple, con fotos, videos y audios", "El cliente firma y el técnico también"])
         + botones(btn("Solicitá una demo", DEMO)),
         img("2025/06/Grupo-527-1.png", "APPro ERP desde la app"))),
 sec(dos(titulo("Novedad · cotización", 'Del presupuesto a la venta: <em>sabé qué se vende y por qué no</em>', "Presupuestos rápidos, claros y profesionales. Tu cliente los recibe por WhatsApp con la opción, sus servicios y todas las formas de pago.")
         + checks(["Productos y servicios en un solo presupuesto", "Del presupuesto a la orden de servicio en un clic", "Presupuestado vs. vendido: medimos la conversión", "Sabé qué se vende para potenciarlo y enfocá el esfuerzo en lo que no se vende"]),
         '<div class="conv-demo" data-r="escala"><span style="--k:0">Presupuestado</span><i style="--k:1">→</i><span style="--k:2">Vendido</span><i style="--k:3">→</i><span style="--k:4">% de venta</span></div>'), "gris"),
 sec(titulo("Para redes y mayoristas", 'Todo conectado, <em>cada cliente con su precio</em>', centro=True)
     + grilla([card("Redes de talleres", "De un taller a una red: casa central con la visión de toda la red, sucursales que operan sobre la misma plataforma y depósitos con mercadería en movimiento. Stock, facturación y rentabilidad en una sola pantalla."),
               card("Revendedores mayoristas", "Cada cliente con su lista de precios, descuentos y condiciones. Consulta el stock en tiempo real antes de pedir, y el pedido entra solo y descuenta de tu stock.")], "g2")),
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
 sec(titulo("Fidelización", 'Marketing, WhatsApp oficial y <em>clientes que vuelven</em>', centro=True)
     + grilla([card("WhatsApp API oficial de Meta", "Chat integrado y envíos masivos con plantillas aprobadas."),
               card("Marketing platform BMP", "Campañas segmentadas por servicio, vehículo y fecha de compra."),
               card("Encuestas NPS y recompensas", "Medí la experiencia de tus clientes y activá premios para el retorno.")], "g3")),
 sec(titulo("Portales y reportes", 'Transparencia para el cliente, el proveedor y <em>la gerencia</em>', centro=True)
     + grilla([card("Mi Garage", "Portal del cliente y de flotas: historial del vehículo y estado de cada orden, desde un QR."),
               card("Portal de proveedores", "Stock de varios proveedores, cotización de lo que no tenés y trazabilidad de cada pedido."),
               card("Reportes gerenciales", "Indicadores online de retorno, recurrencia y checklist, por sucursal y empresa.")], "g3")
     + '<div class="grilla g3" style="margin-top:40px">' + stat("42%", "De la facturación: clientes con más de una compra") + stat("48%", "De las visitas son recurrentes") + stat("+77%", "En ventas post-check") + '</div>', "gris"),
 sec(dos(titulo("Inteligencia artificial", 'SophIA, <em>el cerebro del taller</em>', "Atraviesa los cuatro frentes del negocio: analiza las fotos del checklist, redacta mensajes para WhatsApp y lee facturas de proveedores.")
         + checks(["Análisis visual de daños y desgastes, con evidencia", "Redacción de mensajes y plantillas para WhatsApp", "Lectura de facturas para revisar y aprobar", "La persona siempre confirma: SophIA propone, el equipo decide"])
         + botones(btn("Conocé SophIA", "sophia.html", "linea")),
         img("2026/11/image-8.webp", "SophIA, la inteligencia artificial de APPro"))),
 sec(titulo("Tecnología y datos", 'Tu información, <em>en infraestructura de primer nivel</em>', centro=True)
     + grilla([card("Alojada en AWS", "Los datos de tu negocio viven en la nube de Amazon Web Services."),
               card("Componentes de primer nivel", "APPro se apoya en proveedores reconocidos para cada función."),
               card("Hosting incluido en el abono", "Bases de datos, certificados de seguridad y monitoreo de caídas, sin costo adicional.")], "g3")
     + '<p class="rotulo" style="margin:40px 0 14px;text-align:center">Proveedores con los que trabajamos</p>' + PROV, "gris"),
 sec(titulo("Planes · Argentina", 'Cada plan, <em>en dos partes</em>: software y soporte ERP', centro=True)
     + ERP_PLANES, "gris", id_="planes"),
 sec(titulo("Acompañamiento", 'Un equipo experto <em>te acompaña</em> para que el sistema rinda al 100%', centro=True)
     + grilla([linea("Configuración experta", "Empresas, maestros, listas de precios, usuarios y checklist."),
               linea("Carga inicial", "Migramos clientes, artículos y proveedores, más saldos iniciales."),
               linea("Capacitación", "Cortas, prácticas y grabadas por rol, con soporte directo por WhatsApp."),
               linea("Mejora continua", "Indicadores y plan de acción con las mejores prácticas del mercado llevadas a tus procesos.")], "g2")
     + '<div class="grilla g2" style="margin-top:40px">' + card("Piloto y lanzamiento", "Empezamos por una sucursal y evaluás resultados antes de mover las demás. Lanzamos el día más tranquilo del mes.") + card("Plan escalonado", "Sumamos los módulos del ERP de forma gradual, a tu ritmo. Los equipos que completan la implementación reciben la certificación Bravo en estrategias digitales para el posventa automotriz.") + '</div>'),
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
 sec(dos(titulo("APPro IA", 'Descubrí más sobre <em>APPro IA</em>') + botones(btn("Solicitá una demo gratis", DEMO), btn("Consultá más información", WA, "linea")), yt("VGd3gB-fGHM", "SophIA en APPro"))),
], "SophIA: la asistente de inteligencia artificial de APPro, experta en posventa automotriz.")
