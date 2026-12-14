from lib2 import *

P = {}

# ===================== HOME =====================
feat = [
 ("Inspecciones digitales", "Realizá inspecciones detalladas y emití informes rápidamente.", "2025/06/pantalla-004.png"),
 ("Reportes", "Revisá informes en tiempo real del funcionamiento total de tu centro de servicios.", "2025/06/pantalla-005.png"),
 ("Gestión administrativa", "Emití facturas y controlá tu stock disponible con nuestra solución avalada por Odoo.", "2025/06/pantalla-006.png"),
 ("Escáner de neumáticos", "Escaneá y diagnosticá el estado de los neumáticos con informes rápidos con ScanPro.", "2026/03/grafica-google-app-1024-x-500-px-3.png"),
 ("Oportunidad de venta", "Hacé el seguimiento comercial de manera automática con nuestro módulo de marketing, BMP.", "2025/06/pantalla-008.png"),
 ("Contabilidad, administración, RRHH y mucho más", "Con la tecnología de Odoo accedé a funciones ilimitadas para las necesidades administrativas de tu empresa.", "2025/09/Captura-de-pantalla-2025-09-10-163442.png"),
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
 '<div class="franja"><div class="wrap"><p class="rotulo">Integrado con</p>' + "".join(img("2025/06/" + f, a, style="height:36px;width:auto") for f, a in [("Odoo_Official_Logo.png", "Odoo"), ("image-1-1-300x183.png", "Integración"), ("Anyline.png", "Anyline"), ("chatgpt.png", "ChatGPT"), ("Microsoft.png", "Microsoft")]) + '</div></div>',
 sec(grilla([stat("+10", "Años de experiencia"), stat("+800", "Centros de servicio operando actualmente"), stat("30%", "Incremento de facturación mensual"), stat("40%", "De los clientes que compraron vuelven"), stat("100%", "Duplicamos la cantidad de cotizaciones")]), "chica"),
 sec(dos(titulo("SophIA BraVo", 'Tu asistente IA <em>experta en posventa</em> automotriz', "Con solo una imagen, SophIA completa datos en APPro como patente, marca, modelo o VIN. También interpreta recomendaciones de mantenimiento, detecta el estado de autopartes usadas para el checklist, segmenta clientes y crea contenido para campañas de marketing directo. Y lo mejor: esto recién empieza.") + botones(btn("Ver más", "sophia.html", "linea")),
         img("2026/11/image-8.webp", "SophIA, la asistente de inteligencia artificial de APPro")), "gris"),
 sec(dos(titulo("ScanPro", 'El escáner de neumáticos <em>más tecnológico</em> de la industria', "Escaneá los neumáticos con un dispositivo móvil en minutos, emití informes detallados del estado de los neumáticos y enviá el resultado a tus clientes por WhatsApp.") + botones(btn("Ver más", "scanpro.html", "linea")),
         img("2025/06/mockup-appro-02-980x559.jpg", "ScanPro en APPro"), inv=True)),
 sec(titulo("Casos de éxito", 'Miles de centros de servicio <em>confían en APPro</em>', centro=True)
     + dos('<div class="card sombra" style="padding:32px"><p class="rotulo">Testimonio</p><h3 class="cond" style="font-size:2rem;margin:8px 0">Marsili aumentó sus ventas con mensajes de WhatsApp</h3><p>Descubrí cómo Marsili logró potenciar sus ventas al conectar estratégicamente con sus clientes a través de WhatsApp durante fechas comerciales importantes. Una estrategia sencilla, efectiva y escalable.</p>' + botones(btn("Ver testimonio", "casos-de-exito.html")) + '</div>', yt("sUBCGhfJHWw", "Caso Marsili")), "gris"),
 sec(titulo("Desde el comienzo", 'Prepará tu centro de servicios <em>para el éxito</em>')
     + grilla([linea("Atención en el centro de servicios", "Visualizá y organizá las tareas del centro de servicio con el mejor CRM automotriz."),
               linea("Reportes", "Reportes automáticos sobre tu negocio. Visualizá la información en tiempo real para tomar mejores decisiones."),
               linea("Facturación, contabilidad, administración y RRHH", "Todo en un mismo lugar en nuestro ERP avalado por Odoo."),
               linea("Preventa y prospección", "Registrá la información de tus clientes en minutos y ofrecele un seguimiento comercial."),
               linea("Posventa", "Los clientes particulares o flotas podrán acceder al historial de mantenimiento de sus vehículos.")])),
 PROCESO,
 sec(dos(titulo("App APPro", 'Ahora disponible <em>en Play Store</em>', "Órdenes, checklist, escaneo de neumáticos, firma y multimedia desde el celular del técnico.") + botones(btn("Descargá ahora", PLAY)),
         img("2026/12/appro-webinar-app-celulares.webp", "App de APPro en el celular"))
     + '<div class="telefonos" style="margin-top:40px">' + "".join(img(f"2026/03/{n}-1.png", "Pantalla de la app APPro") for n in [4, 5, 6, 1, 2, 3]) + '</div>', "gris"),
 sec(titulo("Funcionalidades", 'Optimizá todos los aspectos de tu centro <em>con una solución poderosa</em>')
     + grilla([card(t, d, i) for t, d, i in feat], "g3")),
 sec(titulo("Para quién", 'Una solución diseñada para <em>todo tipo de talleres</em>')
     + grilla([card("Lubricentros", "Hacé inspecciones en minutos, creá órdenes de servicio y avisale a tus clientes cuándo tienen que regresar.", "2025/06/Diseno-sin-titulo-2.png"),
               card("Talleres mecánicos", "Creá historiales de vehículo y chequeos digitales integrales, y enviá recordatorios automáticos a tus clientes.", "2025/06/Diseno-sin-titulo-3.png"),
               card("Concesionarias", "Registrá a tus clientes, ofrecé descuentos exclusivos a tu base de datos y hacé seguimiento comercial de manera automática.", "2025/06/Diseno-sin-titulo-4.png"),
               card("Tiendas de llantas y neumáticos", "Escaneá los neumáticos de tus clientes para revisar el estado, emití informes detallados y alertas cuando tengan que hacer el cambio.", "2025/06/Diseno-sin-titulo-1.png")]), "gris"),
 sec(titulo("Confían en nosotros", 'Centros de servicio <em>en toda la región</em>', centro=True)
     + '<div class="marcas">' + "".join(img(l, "Logo de cliente") for l in LOGOS) + '</div>'
     + img("2026/03/LOGOS-EMPRESAS-WEB-1.png", "Empresas que usan APPro", style="margin:40px auto 0")),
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
 sec('<div class="telefonos">' + "".join(img(f"img/{n}.jpg", a) for n, a in [("app-nueva-orden", "Nueva orden por patente"), ("app-checklist", "Checklist de inspección"), ("app-acciones", "Acciones de la orden"), ("app-firma", "Firma de conformidad")]) + '</div>'
     + '<div class="dos" style="margin-top:56px"><div>' + img("img/cotizacion-formas-pago.jpg", "Cotización con precios por forma de pago", style="border-radius:12px;box-shadow:var(--sombra)") + '</div><div>' + img("img/precios-por-pago.jpg", "Precios por forma de pago", style="border-radius:12px;box-shadow:var(--sombra)") + '</div></div>'),
 sec(dos(titulo("Retorno", 'APPro te permite medir <em>el retorno</em> sobre la inversión publicitaria', "Con BMP medí tus campañas de Google, Meta y WhatsApp, y aumentá el ticket promedio y las cotizaciones con la herramienta de inspección más eficiente del mercado."),
         img("2025/09/APPro-SEP25-Original.pptx.png", "Reporte de retorno en APPro")), "azul"),
 sec(titulo("Etapas", 'Una herramienta para <em>cada momento</em> del cliente')
     + grilla([card_num("01", "Preventa y prospección", "Registrá la información de tus clientes en minutos y ofrecele un seguimiento comercial."),
               card_num("02", "Atención en el centro de servicios", "Visualizá y organizá las tareas del centro de servicio con el mejor CRM automotriz."),
               card_num("03", "Posventa", "Los clientes particulares o flotas podrán acceder al historial de mantenimiento de sus vehículos."),
               card_num("04", "Reportes", "Reportes automáticos sobre tu negocio, en tiempo real, para tomar mejores decisiones.", True)])),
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
P["appro-erp.html"] = ("APPro ERP", [
 hero(img("img/logo-appro-erp.png", "APPro ERP", style="height:72px;width:auto"), '<span class="pre">Todo lo que necesitás para administrar, operar, vender y fidelizar,</span>en una <em>sola plataforma</em>',
      "En la mayoría de los talleres, las herramientas de gestión no están realmente adaptadas al negocio. Por eso creamos APPro ERP, la solución integral desarrollada por BraVo Digital Solutions en conjunto con Odoo, y potenciada por la experiencia de más de 10 años de APPro en el rubro de la posventa automotriz.",
      btn("Solicitá una demo", DEMO) + btn("Ver precios", "precios.html", "linea"), mp4("2025/07/VID-20250730-WA0061.mp4"),
      extra='<p style="margin-top:14px">APPro ERP combina tecnología de clase mundial con un conocimiento profundo de cómo funciona un centro de servicio… desde la recepción hasta el seguimiento posventa.</p>'),
 sec(dos(titulo("¿Qué es APPro ERP?", 'Un ERP especializado, pensado <em>desde el primer día</em> para tu operación', "APPro ERP no es un sistema genérico adaptado al taller. Es una plataforma que integra todas las áreas críticas de tu negocio con enfoque 100% automotriz:")
         + checks(["Gestión administrativa y contable", "Inventarios", "Recepción, órdenes de trabajo y control técnico", "Historial de vehículos, cotizaciones y turnos", "Scanner de neumáticos, checklist digital", "Campañas automatizadas por WhatsApp y email", "CRM y seguimiento de clientes", "IA aplicada a la información del sistema y experta en posventa automotriz"])
         + '<p style="margin-top:18px">Todo esto, integrado en un solo sistema, con interfaces intuitivas y adaptables a tu forma de trabajar.</p>',
         img("2025/07/1-e1753878713236-480x270.png", "APPro ERP"))),
 sec(titulo("Beneficios reales", 'Todo lo que necesita tu centro de servicios <em>en un mismo lugar</em>')
     + checks(["Aumentá la eficiencia de tu equipo técnico y administrativo", "Digitalizá procesos y reducí el uso de papel", "Fidelizá clientes con comunicaciones automáticas y personalizadas", "Tené control total sobre ingresos, servicios y resultados", "Escalá tu negocio sin complicaciones"])
     + grilla([card("Ahorrá tiempo", "Ahorrá tiempo en la carga manual de entradas y la emisión de presupuestos.", "2025/06/01-980x980.png", True),
               card("Aumentá la eficiencia", "Agilizá las tareas de cada uno de los procesos de tu centro de servicios.", "2025/06/02-980x980.png", True),
               card("Integrá toda tu información", "Toda la información de tus clientes en un mismo sistema: desde la emisión de presupuestos hasta la emisión de facturas.", "2025/06/03-980x980.png", True)], "g3").replace('<div class="grilla g3">', '<div class="grilla g3" style="margin-top:40px">'), "gris"),
 sec(dos(titulo("Toda la tecnología en un mismo sistema", 'Código abierto, <em>sin restricciones</em>, hecho para la industria automotriz', "Un software empresarial de código abierto y sin restricciones, ahora personalizado para la industria automotriz.") + botones(btn("Solicitá una demo", DEMO)),
         img("2025/06/Grupo-527-1.png", "APPro ERP integrado con Odoo"))),
 sec(titulo("Integra con", 'Integra <em>con</em>')
     + grilla(['<div class="card">' + linea("Gestión empresarial", "") + checks(["Facturación", "Contabilidad", "Gastos", "Gestión de stock", "Y mucho más…"]) + '</div>',
               '<div class="card">' + linea("Posventa automotriz", "") + checks(["Registro de clientes y vehículos", "Checklist vehicular", "Recordatorios automáticos", "Seguimiento comercial y oportunidades de venta", "Y mucho más…"]) + '</div>'], "g2")
     + '<div class="grilla g3" style="margin-top:40px">' + "".join(img(f"2025/06/{f}", "Integración APPro ERP") for f in ["Grupo-533.png", "Grupo-530.png", "Grupo-532.png"]) + '</div>'
     + '<div class="chips" style="margin-top:40px;justify-content:center">' + "".join(f'<span class="chip">{t}</span>' for t in ["Integral", "Simple", "Automático", "Escalable", "Garantía BraVo"]) + '</div>', "gris"),
], "APPro ERP: la solución integral de BraVo y Odoo para centros de servicio automotriz.")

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
