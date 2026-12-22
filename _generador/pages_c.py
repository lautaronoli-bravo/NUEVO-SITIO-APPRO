import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "content"))
from lib2 import *
from legal import LEGAL

P = {}
VID = "https://autopartespro.com/video/tutoriales/"

# ===================== TESTIMONIOS =====================
T = [("La implementación de APPro nos permitió digitalizar varios procesos y tener un mayor control de las operaciones, así también un mejor seguimiento post venta. Asimismo la herramienta del checklist nos ayudó a incrementar el ticket promedio.", "Facundo Sacco", "AutoEquipe (Michelin) · Argentina"),
     ("El salto de calidad que nos brinda la plataforma no tiene precedente, si bien estamos en un rubro hostil y rústico, APPro es el inicio de la era digital en nuestros puntos de venta. Tener el historial de servicios realizados de nuestros clientes y recordarle los próximos a realizar es la clave para la fidelización y estar a la altura de los requisitos del rubro a nivel mundial.", "Franco Marsili", "Marsili (Bridgestone) · Argentina"),
     ("En nuestra empresa Pyl, el CRM APPro nos permitió estar más cerca de nuestros actuales y potenciales clientes, por consecuencia, incrementamos la tasa de conversión gracias al seguimiento estadístico que se puede efectuar en todas las atenciones y obtuvimos mayor celeridad en los procesos brindados.", "Gustavo Torres", "Pyl (Pirelli) · Argentina"),
     ("Desde Grupo Milla, sentimos que es un sistema muy interesante, ya que nos facilitó muchísimo el ingreso de los autos que entran y salen de todas las sucursales y además poder ver el seguimiento de lo que se les realiza / mantienen, ya que es un trabajo muy difícil de poder llevar un registro y con APPro lo pudimos lograr.", "Azul Manrique", "Grupo Milla (Bridgestone) · Argentina"),
     ("Sin exagerar, desde El Rápido nos fascinó lo intuitivo y fácil de usar que es el sistema. Por otro lado, tenemos muy buenos resultados por la parte marketing donde tenemos varias ideas como sorteos.", "Guido", "El Rápido (Fate) · Argentina"),
     ("Para Cumbre, Autopartes Pro CRM nos permitió realizar un gran avance hacia el control de los procesos comerciales y de taller en las distintas sucursales.", "Bruno Zarate", "Cumbre · Argentina"),
     ("El proceso de implementación fue muy bien recibido por nuestros empleados.", "Polyllantas", "México"),
     ("La funcionalidad de medir el retorno de la inversión en marketing es clave para poder optimizar nuestras campañas.", "Goller", "México"),
     ("El Checklist digital nos permitió aumentar el monto del ticket total y el retorno de los clientes.", "Rosmi", "Argentina")]
RAU = """El CRM de APPro nos ha permitido subir nuestra facturación, generando más ventas de servicios y de artículos en nuestras empresas. Gracias a las herramientas que tiene el CRM hemos podido brindarles un trato automatizado y personalizado a nuestros clientes; de esta manera mejoramos la experiencia de estos mismos en nuestras instalaciones, midiendo mediante encuestas de satisfacción a todo nuestro personal y teniendo objetivos a corto, mediano y largo plazo. Con el checklist generamos más ventas de servicios en mecánica y con la plataforma Mi Garage logramos mantener informados continuamente a nuestros clientes del estado de su vehículo en nuestros talleres y así también controlar la mano de obra de nuestros empleados. Empezamos con nuestra sucursal Rau Motors Norte en septiembre del año 2022; al tener buenos resultados y ver el incremento en nuestras ventas de servicio, el directorio decidió implementar el CRM en nuestra central desde enero del año 2023. Ahora ya podemos medir ambos talleres y, un punto muy importante, hemos podido trabajar en equipo, organizar mejor el taller con citas previas y, mediante las solicitudes de presupuestos, cerrar más ventas de servicios."""
RAU_L = ["Mejoramos los tiempos de respuesta por WhatsApp.", "Maximizamos las oportunidades de ventas.", "Mejoramos la productividad.", "Reforzamos la comunicación interna de la empresa.", "Mejoramos el seguimiento de cada vehículo que ingresa a nuestros talleres.", "Fidelizamos a nuestros clientes y captamos nuevos clientes.", "Enlazamos nuestras campañas publicitarias al CRM y logramos concretar más ventas de servicios mediante nuestro call center 24/7."]
PAIS_DE = {"Argentina": "ar", "México": "mx", "Brasil": "br", "Bolivia": "latam"}
cita = lambda q, n, e: f'<div class="cita" data-pais="{PAIS_DE.get(e.split("·")[-1].strip(), "latam")}"><blockquote>{q}</blockquote><div><h3>{n}</h3><p class="peque">{e}</p></div></div>'
P["testimonios.html"] = ("Testimonios", [
 hero("Testimonios", '<span class="pre">Lo que dicen</span>nuestros <em>clientes</em>', "Centros de servicio de Argentina, México y Bolivia cuentan cómo trabajan con APPro ERP.", btn("Ver casos de éxito", "casos-de-exito.html") + btn("Solicitá una demo", DEMO, "linea"), solo=True),
 sec(grilla([cita(*t) for t in T[:6]], "g3 carrusel"), "gris"),
 sec(dos('<div class="cita"><blockquote>' + RAU + '</blockquote><div><h3>Noelia Rau</h3><p class="peque">Rau Motors · Bolivia</p></div></div>', titulo("Rau Motors", 'Siete resultados <em>en dos talleres</em>') + checks(RAU_L))),
 sec(grilla([cita(*t) for t in T[6:]], "g3 carrusel"), "gris"),
], "Testimonios de centros de servicio que usan APPro ERP.")

# ===================== TUTORIALES =====================
TA = [("¿Cómo generar una nueva entrada?", "01-VIDEO-Tutorial%20Appro.mp4"), ("Una vez generado el vehículo, ¿cómo pasar de estado?", "02-VIDEO-Tutorial%20Appro.mp4"), ("Estado de orden de servicio", "03-VIDEO-Tutorial%20Appro.mp4"),
      ("¿Cómo generar un checklist?", "04-VIDEO-TutorialAppro.mp4"), ("¿Cómo generar acciones en un checklist para incrementar tus ventas?", "05-VIDEO-TutorialAppro.mp4"), ("Oportunidades de venta", "06-VIDEO-TutorialAppro.mp4"),
      ("¿Cómo hacer el seguimiento de las alertas enviadas?", "07-VIDEO-TutorialAppro.mp4"), ("¿Cómo crear usuarios en APPro ERP?", "08-VIDEO-TutorialAppro.mp4"), ("¿Cómo configurar la agenda para crear citas?", "09-VIDEO-TutorialAppro.mp4"),
      ("¿Cómo cargar productos y servicios?", "10-VIDEO-TutorialAppro.mp4"), ("Uso de segmentación de APPro ERP", "Uso%20de%20segmentaci%C3%B3n%20de%20APPro.mp4"), ("Visualizar retornos de campañas", "Visualizar%20retornos%20de%20campa%C3%B1as.mp4")]
TB = [("¿Cómo activar, desactivar o editar alarmas en BMP?", "01-VIDEO-TutorialBMP.mp4"), ("¿Cómo ver los códigos de reemplazo?", "02-VIDEO-TutorialBMP.mp4"), ("Configurar template por WhatsApp", "03-VIDEO-TutorialBMP.mp4"),
      ("Programar envíos BMP", "04-VIDEO-TutorialBMP.mp4"), ("Segmentar y enviar por WhatsApp y correo electrónico", "05-VIDEO-TutorialBMP.mp4"), ("Base de datos externa", "06-VIDEO-TutorialBMP.mp4"), ("Crear templates de WhatsApp", "07-VIDEO-TutorialBMP.mp4")]
tut = lambda i, t, f: f'<div class="card"><div class="video" style="box-shadow:none"><video src="{VID}{f}" controls preload="none" playsinline></video></div><p class="rotulo" style="margin-top:6px">Tutorial {i}</p><h3>{t}</h3></div>'
P["videos-tutoriales.html"] = ("Videos tutoriales", [
 hero("Tutoriales", '<span class="pre">Aprendé a usar</span><em>APPro ERP y BMP</em>', "Mirá nuestros video tutoriales para aprender de forma fácil a usar nuestros sistemas.", btn("Tutoriales APPro ERP", "#appro") + btn("Tutoriales BMP", "#bmp", "linea"), solo=True),
 sec(titulo("Tutoriales APPro ERP", 'Tutoriales <em>APPro ERP</em>') + grilla([tut(i + 1, t, f) for i, (t, f) in enumerate(TA)], "g3"), "gris", "appro"),
 sec(titulo("Tutoriales BMP", 'Tutoriales <em>BMP</em>', "Mirá nuestros video tutoriales para aprender de forma fácil a usar el sistema.") + grilla([tut(i + 1, t, f) for i, (t, f) in enumerate(TB)] + [f'<div class="card">{yt("SdC6oZGh7BM", "BMP + Inteligencia Artificial")}<p class="rotulo" style="margin-top:6px">Tutorial 8</p><h3>BMP + Inteligencia Artificial</h3></div>'], "g3"), "", "bmp"),
], "Videos tutoriales de APPro ERP y BMP.")

# ===================== SCANNER DE NEUMÁTICOS =====================
P["scanner-de-neumaticos.html"] = ("Scanner de neumáticos", [
 hero("Scanner de llantas", '<span class="pre">Captura instantánea de datos de</span>neumáticos <em>y vehículos</em>', "Mejorá tus operaciones y servicio al cliente con la captura de datos móviles.", "",
      contacto("Pedí información", "Escribinos por WhatsApp o agendá una reunión y te mostramos el scanner funcionando.")),
 sec(dos(titulo("¿Qué es un escáner de llantas?", '¿Qué es un <em>escáner de llantas</em>?', "Esta tecnología captura el DOT y la medida de la llanta en el primer paso, y luego toma los datos de la profundidad de la banda de rodadura y brinda un reporte por cada llanta que se midió en cuestión de segundos. Este sistema elimina los errores humanos, acelera los procesos de inspección y mejora la seguridad de los conductores. Según estudios, esta tecnología puede ser 330% más rápida que los métodos tradicionales, lo que reduce el tiempo de inspección y los costos operativos."), yt("dxiT4UWiloM", "Escáner de llantas")), "gris"),
 sec(titulo("¿Qué lo hace único?", '¿Qué hace único a este <em>escáner de llantas</em>?', "No solo podrás enviar al cliente de forma digital un reporte del estado de sus llantas, sino también recordatorios automáticos sugiriendo realizar el reemplazo o una revisión.")
     + grilla([card("Inspección en segundos", "Mide la profundidad de la banda de rodadura y detecta desgastes peligrosos con precisión digital, mejorando la seguridad del cliente en las carreteras.", "2024/07/Grupo-38.png", True),
               card("Automatización y datos accionables", "Captura y analiza datos de la llanta en tiempo real, ofreciendo información inmediata para la toma de decisiones estratégicas.", "2024/07/Grupo-36.png", True),
               card("Velocidad y reducción de costos", "Inspecciona las llantas hasta un 330% más rápido, reduciendo el tiempo de trabajo y errores humanos, mientras optimiza recursos.", "2024/07/Grupo-41-300x210.png", True)], "g3")),
 sec(titulo("Beneficios", 'Beneficios de usar APPro ERP <em>en tu centro de servicios</em>')
     + grilla([card("Optimización del tiempo", "Realizá inspecciones completas en menos de 60 segundos, permitiendo atender a más clientes.", "2024/07/Grupo-44.png", True),
               card("Reducción de costos", "Minimizá los gastos relacionados con inspecciones manuales y mejorá la gestión de inventarios.", "2024/07/Grupo-45.png", True),
               card("Movilidad y flexibilidad", "Compatible con dispositivos móviles, ideal para talleres de cualquier tamaño.", "2024/07/Grupo-46.png", True)], "g3"), "gris"),
], "Escáner de llantas: captura de DOT, medida y profundidad de banda con el celular.")

# ===================== CHECKLIST =====================
P["checklist.html"] = ("Checklist digital", [
 hero("Checklist digital", '<span class="pre">La importancia de la</span>inspección <em>vehicular</em>', "Objetivo: obtener un diagnóstico del auto de un cliente. ¡Si el chequeo es digital, mucho mejor!", btn("Solicitá una demo", DEMO), img("img/app-checklist.jpg", "Checklist digital en la app de APPro ERP")),
 sec(titulo("En la app", 'El checklist, <em>paso a paso</em>', "Desde el celular del técnico, en la fosa: sin papeles ni planillas.", centro=True)
     + '<div class="telefonos carrusel angosto" style="margin-top:32px">' + "".join(f'<figure>{img(f"img/app-{a}.jpg", t)}<figcaption>{c}</figcaption></figure>' for a, t, c in [
         ("acciones", "App de APPro ERP: acciones de la orden", "1. Abrí la orden y elegí Checklist"),
         ("checklist", "App de APPro ERP: checklist de alineación y balanceo", "2. Marcá OK, preventivo o cambio"),
         ("multimedia", "App de APPro ERP: videos y audios de la orden", "3. Sumá fotos, videos y audios"),
         ("firma", "App de APPro ERP: firma de conformidad del cliente", "4. El cliente firma en el celular")]) + '</div>', ""),
 sec(grilla([linea("65% compra con ayuda visual", "El 65% de los clientes compran los servicios recomendados cuando hay una ‘ayuda visual’. Ayuda a enfocarse en los temas que son relevantes a discutir."),
             linea("Más facturación", "Impulsa la facturación y aporta gran valor al cliente."),
             linea("Cada servicio, explicado", "Poner énfasis en lo que implica cada servicio y las razones que hacen necesario el trabajo."),
             linea("Clientes que vuelven", "Conexión con los clientes a través de un claro entendimiento de las prioridades que requiere su vehículo, para hacer que el cliente regrese."),
             linea("Más confianza, más ventas", "Lográ una mejor comunicación con el cliente brindando mayor confianza y, por lo tanto, ventas adicionales.")], "g3")),
 sec(titulo("Resultados", 'Resultados del checklist de un <em>centro de servicios promedio</em>', centro=True) + grilla([stat("+30%", "Facturación"), stat("+40%", "Cotizaciones post-check")]), "azul"),
], "La importancia de la inspección vehicular digital.")

# ===================== SOLUCIONES =====================
ETAPAS = [("Preventa y prospección", "2021/06/1.png", ["Integraciones: integrable con ERP, Mercado Libre, Mercado Pago, Mailchimp, Survey Monkey y otras plataformas que permiten automatizar los procesos.", "Marketing digital: aumentá las solicitudes de presupuesto y medí el retorno de inversión en marketing.", "Gestión de citas: permití que tus clientes autogestionen turnos o que los empleados organicen la agenda de manera profesional.", "CRM – Prospección: el equipo comercial podrá gestionar las oportunidades de venta de manera organizada y proyectar el cierre de negocios."]),
          ("Atención en el centro de servicios", "2021/06/2.png", ["Agenda: visualizá y organizá las tareas del centro de servicio.", "Presupuestos y órdenes de servicio: eliminá el papel definitivamente y construí una base de datos sólida.", "Aprobación del cliente: el cliente podrá aprobar digitalmente presupuestos y órdenes de servicio con fotos y videos compartidos desde el centro de servicio.", "Checklist digital APPro ERP: aumentá el ticket promedio y los presupuestos con la herramienta de inspección más eficiente del mercado."]),
          ("Posventa", "2021/06/3.png", ["Recordatorios automáticos y alertas personalizadas: la información registrada en las órdenes de servicio y el checklist digital permitirá mantener informado al cliente, promover el mantenimiento preventivo y aumentar las visitas al centro de servicios.", "Acceso del cliente: los clientes particulares o flotas podrán acceder al historial de mantenimiento de sus vehículos.", "Seguimiento comercial personalizado, utilizando la herramienta de oportunidades comerciales."]),
          ("Reportes", "2021/06/4.png", ["Encuesta de satisfacción: sabé si tenés clientes promotores o detractores con la medición del NPS (Índice de Promotores Netos) y otros indicadores sobre el nivel de atención de tus centros de servicio.", "Reportes gerenciales: reportes en Power BI de toda la información clave para la gestión y toma de decisiones del negocio.", "Medición de ROAS: medición del retorno de inversión en las campañas de marketing."])]
BEN = [("Base de datos única", "Administración de base de datos única."), ("Integración digital", "Integrá todas las plataformas digitales que necesitás para trabajar en un solo lugar."), ("Proceso de ventas eficaz", "Facilita el proceso de ventas con información para el vendedor y el cliente."),
       ("Control de personal", "Ahora podés controlar la eficiencia de cada persona que trabaje en la empresa."), ("Taller digitalizado", "Digitalizá la operación del taller y generá reportes para gestionar la información."), ("Historial de clientes", "Se crea de forma automática el historial del cliente, accesible por los usuarios de la empresa."),
       ("Máxima seguridad y confidencialidad", "El sistema y los datos se encuentran alojados en AWS (Amazon Web Services)."), ("Automatización de marketing", "Enviá a tus clientes emails automáticos recordándoles regresar."), ("Medición de ROI", "Ahora podés medir el retorno de inversión de forma rápida y visual.")]
P["soluciones.html"] = ("Soluciones", [
 hero("Soluciones", '<span class="pre">Digitalizá tu</span>centro de servicio <em>automotriz</em>', "Aumentá las ventas y la satisfacción de tus clientes, en cada etapa del recorrido.", btn("Solicitá una demo", DEMO) + btn("Ver precios", "precios.html", "linea"), solo=True),
 "".join(sec(dos(f'<p class="rotulo">Etapa {i + 1}</p><h2 class="display" style="margin:12px 0 22px">{t}</h2>' + checks(items), img(im, t), inv=i % 2 == 1), "gris" if i % 2 == 0 else "") for i, (t, im, items) in enumerate(ETAPAS)),
 sec(titulo("Beneficios adicionales", 'Beneficios <em>adicionales</em>') + grilla([linea(t, d) for t, d in BEN], "g3"), "azul"),
 sec(titulo("Por tipo de negocio", 'Para tu <em>tipo de negocio</em>', "Elegí la página de tu rubro para ver cómo APPro ERP se adapta a tu operación.") + botones(*[btn(t, h, "linea") for t, h in __import__("pages_d").LINKS]), "gris", id_="por-tipo"),
], "Soluciones de APPro ERP para preventa, atención, posventa y reportes.")

# ===================== ACTUALIZACIÓN APPRO IA 2.5 =====================
P["actualizacion-appro-ia.html"] = ("Actualización a APPro IA 2.5", [
 hero("Actualización", '<span class="pre">APPro IA 2.5</span>ya está <em>aquí</em>', "Más rápida, más inteligente y pensada exclusivamente para tu taller. ¡Sé de los primeros en actualizarte a APPro IA 2.5!", btn("Quiero actualizarme", DEMO) + btn("Consultá por WhatsApp", WA, "linea"), solo=True),
 sec(titulo("¿Qué trae de nuevo?", '¿Qué trae <em>de nuevo</em>?')
     + grilla([card_num("01", "SophIA IA automotriz", "Asistente especializado que registra información de clientes y vehículos con imágenes, detecta inconvenientes y da recomendaciones que podrás cargar en el checklist."),
               card_num("02", "Checklist digital", "Control completo del estado del vehículo con fotos y observaciones desde cualquier dispositivo."),
               card_num("03", "Cotizador express", "Presupuestá con todos los métodos de pago en menos de un minuto."),
               card_num("04", "Firma digital", "Facilita la aprobación de presupuestos y órdenes de servicio sin papeles."),
               card_num("05", "Reportes en tiempo real", "Conocé el rendimiento de tu centro de servicio al instante."),
               card_num("06", "APPro ERP integrado", "Emití facturas y gestioná todo en un único sistema.", True)], "g3"), "gris"),
], "APPro IA 2.5: SophIA, checklist digital, cotizador express, firma digital, reportes y ERP.")

# ===================== LANZAMIENTO 2.6 =====================
PL = "img/wp/plugins/Final-Espana/assets/"
HOR = [("11:00", "Ciudad de México · Centroamérica", "Horario CDMX"), ("12:00", "Panamá · Colombia · Perú · Ecuador", "Hora base del webinar"), ("13:00", "Chile · Bolivia · Venezuela · R. Dominicana · Puerto Rico", "Horario continental"), ("14:00", "Argentina · Uruguay · Brasilia · São Paulo", "Brasilia y São Paulo (BSB/SP)")]
P["lanzamiento-appro-2-6.html"] = ("APPro 2.6 — Lanzamiento para talleres", [
 hero("Webinar regional · APPro 2.6", '<span class="pre">Tu taller ya</span>te está <em>hablando</em>', "Una nueva forma de conectar cada señal de tu operación con la próxima acción comercial. Viernes 14 de agosto · 12:00 Panamá · YouTube privado · Registro gratuito.", "",
      contacto("Reservá tu lugar", "Escribinos por WhatsApp y te enviamos el acceso privado y los recordatorios del evento.", cal=""),
      extra='<p style="margin-top:14px;font-weight:700;color:var(--azul)">SophIA ya está lista para mostrarte APPro 2.6 en acción, en vivo.</p>'),
 sec(titulo("Horarios regionales", 'Un solo webinar, <em>cinco horas locales</em>', "Elegí tu franja según tu país. La transmisión es la misma en todos los horarios.") + grilla([f'<div class="card"><b class="cond" style="font-size:2.4rem;font-style:italic">{h}</b><h3>{z}</h3><p class="peque">{d}</p></div>' for h, z, d in HOR]) + '<p class="peque" style="margin-top:16px">Si tu país no aparece en la tabla, elegí la franja horaria más cercana.</p>', "gris"),
 sec(titulo("Qué se verá en el webinar", 'No son más funciones. Son <em>mejores próximos pasos</em>.') + grilla([linea("Evidencia que activa", "IA visual, checklist y reportes. Cada foto deja de ser un archivo suelto y se vuelve parte del contexto de la próxima acción."), linea("Datos que ordenan", "Gestión, métricas y control. La información del taller deja de competir entre planillas y se vuelve una sola conversación operativa."), linea("Comunicación que vende", "Chat, marketing, fidelización y seguimiento. Cada interacción con el cliente queda registrada y lista para el próximo paso comercial.")], "g3")),
 sec(dos(titulo("Demostración de producto", 'Mirá la señal. <em>Entendé la historia.</em>', "De la recepción al cierre: una conversación más clara con lo que ya está pasando en tu taller. 45 minutos · APPro 2.6 · SophIA en acción · preguntas en vivo.") + checks(["Gestión y métricas conectadas.", "Reportes y evidencia visual.", "Acciones comerciales más claras."]), img(PL + "product/reporte-powerbi-1.png", "Pantalla real del módulo de reportes")), "gris"),
 sec(dos(titulo("SophIA · asistente de APPro 2.6", 'SophIA convierte evidencia en <em>próximas acciones</em>.', "Una foto del taller puede activar contexto, sugerencias y una comunicación más clara para el cliente. SophIA no reemplaza decisiones: las prepara.") + '<div class="chips"><span class="chip">Contexto operativo</span><span class="chip">Sugerencias accionables</span></div>', img(PL + "sophia/sophia-bravo-2.png", "SophIA"), inv=True)),
 sec(titulo("Casos reales", 'El software se ve. <em>La operación se vive.</em>', "Técnicos y asesores usando tecnología en situaciones reales de servicio.") + grilla([card("Recepción", "El primer contacto del cliente, ya conectado al sistema.", PL + "product/encuesta-mobile-1.png"), card("Servicio", "El estado del trabajo siempre visible y conversable.", PL + "product/encuesta-mobile-2.png"), card("Entrega", "Cierre con evidencia, comunicación y próximo paso definidos.", PL + "product/encuesta-mobile-3.png")], "g3"), "gris"),
 sec(titulo("Planes", 'Una familia de planes para <em>cada etapa del taller</em>.', "Conocé los planes vigentes en APPro ERP y descubrí cuál se ajusta a la operación actual de tu negocio.")
     + grilla([card("Digital", "Cotizaciones y órdenes digitales para empezar a ordenar la operación desde el primer día.", extra=checks(["Cotizador profesional", "Órdenes de servicio digitales", "Historial por vehículo"])),
               card("Smart", "Más control, métricas y comunicación con el cliente para talleres en crecimiento.", extra=checks(["Todo lo de Digital", "Reportes y métricas clave", "Chat y recordatorios automáticos"])),
               card("Vision · destacado", "Evidencia visual, IA y trazabilidad completa para talleres que ya operan a escala.", extra=checks(["Todo lo de Smart", "IA visual y evidencia fotográfica", "Fidelización y seguimiento avanzado"])),
               card("ERP", "Integración operativa con inventario, compras, cuentas corrientes y tesorería para centros de servicio.", extra=checks(["Todo lo de Vision", "Inventario y compras", "Cuentas corrientes y tesorería"]))])
     + '<div class="card oscura" style="margin-top:28px"><h3>Ganá 1 licencia Pro hasta fin de 2026.</h3><p>Participan asistentes presenciales y virtuales. Si quien gana ya tiene una licencia, se bonifica una. Si tiene varias, el beneficio alcanza a una sola licencia.</p></div>' + '<div class="botones" style="margin-top:24px">' + btn("Ver precios", "precios.html", "linea") + '</div>'),
], "Webinar regional de lanzamiento de APPro 2.6.")

# ===================== BRAVO ACADEMY =====================
CL = [("Clase 1 · 11/08 · 9 h MX / 11 h ARG", "Intro al curso. Marketing digital y contenidos", ["Planificación e ideación de contenido.", "Calendario de contenidos.", "Herramientas para programar posts en Instagram, Facebook y Twitter.", "Email marketing (cómo crear bases de datos, diseñar plantillas de email y enviarlas).", "Google My Business.", "Principios básicos de community management.", "Medición de resultados."], "Duración: 2 h · Apertura y exposición sobre el futuro de la industria: Eduardo Minardi · Presentadores: Facundo Belini, Ramiro Pineda"),
      ("Clase 2 · 17/08 · 9 h MX / 11 h ARG", "Medios. Marketing de resultados", ["Herramientas publicitarias de Google.", "Herramientas publicitarias de Facebook.", "Tipos de campañas.", "Remarketing en ambas plataformas.", "Creación y optimización de anuncios.", "Configuración de cuentas publicitarias.", "Funnel de conversión.", "Plan de medios.", "Medición de resultados de las campañas."], "Duración: 2 horas · Presentadores: Walter Batto Roth, Facundo Grosso"),
      ("Clase 3 · 24/08 · 9 h MX / 11 h ARG", "E-commerce y generación de leads", ["Marketplaces (Mercado Libre y Amazon).", "E-commerce propio.", "Mouseflow: escaneo de tráfico en web / e-commerce.", "Activar / gestionar leads con CRM.", "Gestión activa: contact center."], "Duración: 2 horas · Presentadores: Marcia Videla, Alexander Montanaro, Emilio Diaz"),
      ("Clase 4 · 31/08 · 9 h MX / 11 h ARG", "Digitalización y gestión del cambio", ["Punto de venta: digitalización de información de centro de servicios (presupuestos, órdenes de servicio, planillas de inspección).", "Gestión eficiente del cambio: del papel a la digitalización."], "Duración: 2 horas · Presentadores: Martín Sacristán, Bernardo Aguinaga"),
      ("Clase 5 · 07/09 · 9 h MX / 11 h ARG", "Analytics, reportes. Cierre del curso", ["Reportes en Power BI y Google Data Studio.", "Data analytics (segmentación de clientes, reportes comerciales, ROI, etc.)."], "Duración: 2 horas · Presentadores: Paola Marotta, Gabriela Menezes · Cierre: Ignacio Minardi, Matías Borges")]
PRES = [("Eduardo Minardi", "Reino Unido", "Ejecutivo con más de 35 años de desempeño exitoso en puestos C-suite en cuatro continentes en la industria del neumático. Con sede en Londres, apoya a directores ejecutivos y líderes de todo el mundo que necesitan transformar sus negocios y organizaciones.", "2021/07/EM.jpeg"),
        ("Matías Borges", "Argentina", "Ejecutivo con más de 20 años de experiencia en ventas y marketing en la industria del neumático en puestos directivos en varios países de Latinoamérica y USA.", "2021/07/MB2-1.jpeg"),
        ("Paola Marotta", "Argentina", "15 años de experiencia en planificación estratégica para la industria del neumático y experiencia del cliente para la industria automotriz.", "2021/07/PMM.jpeg"),
        ("Ignacio Minardi", "Argentina", "Experto en tecnología. Emprendedor serial.", "2021/07/IM.jpeg"),
        ("Marcia Videla", "Argentina", "10 años de experiencia en desarrollo comercial offline y online en la industria autopartista. Consultora certificada Mercado Libre.", "2021/07/1581077544019.jpg"),
        ("Alexander Montanaro", "Costa Rica", "Ejecutivo con más de 20 años de experiencia en ventas, marketing y dirección general en la industria del neumático. Consultor certificado Mercado Libre.", "2021/07/pp-1.jpg"),
        ("Ramiro Pineda", "USA", "Consultor con experiencia en marketing digital en corporaciones de neumáticos.", "2021/07/Ramiro-foto.jpeg"),
        ("Walter Batto Roth", "Argentina", "Experto en marketing digital. Consultor y profesor en Coder House. Consultor certificado Google.", "2021/07/1604631436340-2.jpg"),
        ("Facundo Belini", "Argentina", "Experto en contenidos y marketing digital para la industria autopartista y neumáticos. Consultor certificado Google.", "2021/07/fac.png"),
        ("Facundo Grosso", "Argentina", "Experto en marketing de performance para la industria del neumático. Consultor certificado Google.", "2021/07/grossssss-2.jpeg"),
        ("Bernardo Aguinaga", "Ecuador", "Consultor con experiencia en expansión de empresas y gestión del cambio.", "2021/07/1614885475201.jpg"),
        ("Martín Sacristán", "Argentina", "Operador de centro de servicio automotriz e implementador de CRM.", "2021/07/1551470983126.jpeg"),
        ("Constanza Spinzanti", "Argentina", "Experta en contact center de neumáticos.", "2021/08/coni.png"),
        ("Emilio Diaz", "Argentina", "Experto en contact center de neumáticos.", "2021/07/WhatsApp-Image-2021-07-13-at-17.09.52.jpeg")]
AWA = "https://wa.me/5491141889097"
P["bravo-academy.html"] = ("BraVo Academy", [
 hero("BraVo Academy", '<span class="pre">El curso de estrategia comercial</span>más completo para la industria <em>del neumático</em>',
      "Cursos de clases semanales. En este curso aprenderás todo lo que necesitás para llevar a tu negocio al próximo nivel: 5 clases de 2 horas, dictadas por expertos en el rubro de neumáticos y digital. Inicio próxima edición: 11 de agosto de 2021.",
      btn("Inscribirse", "https://bit.ly/BraVoAcademyARG") + btn("Consultas en línea", "https://wa.me/5491141889097", "linea"),
      img("2021/07/New_Website_Blue_Mockup_Instagram_-_Laptop__1_-removebg-preview-480x480-1.png", "BraVo Academy"),
      extra='<p style="margin-top:14px">Introducción y cierre brindados por Eduardo Minardi (Ex Executive Officer Bridgestone Japan, Chairman Americas, USA, Chairman EMEA) y Matías Borges (Ex Sales and Marketing Executive in Bridgestone LATAM).</p>'),
 sec(dos(titulo("¡Llegó el momento de dar el gran salto!", '¡Llegó el momento de <em>dar el gran salto</em>!', "A lo largo de este curso aprenderás a gestionar las ventas y el marketing de tu centro de servicios de manera integral: marketing digital, contenidos, pauta publicitaria, e-commerce, digitalización, gestión del cambio, data analytics y muchas cosas más.")
         + '<p style="margin-top:14px">Nuestros especialistas cuentan con una amplia trayectoria que avala sus conocimientos. Además, cada uno de ellos tiene experiencia en el mundo de los neumáticos.</p>',
         '<div class="card">' + checks(["Dirigido a: responsables de ventas y marketing de organizaciones de la industria del neumático.", "Contenidos: se compartirán los materiales de presentación y las grabaciones de las clases quedarán disponibles.", "Certificado: «Experto en Digitalización para Centros de Servicio Automotriz».", "Bonus 1: reunión de consultoría individual con un experto, para ayudarte a implementar los conocimientos adquiridos.", "Bonus 2: 3 meses de uso gratuito de APPro ERP, CRM especializado para la posventa automotriz."]) + '</div>'), "gris"),
 sec(titulo("Precios", 'Precios <em>del curso</em>') + grilla([card("Inscripción general", "USD 200", extra=btn("Inscribirse", "https://bit.ly/BraVoAcademyARG", "linea")), card("Socios Andellac y sponsors", "USD 140", extra=btn("Pagar", "https://bit.ly/BraVoAcademyAndellacSponsors", "linea")), card("Participantes de Argentina", "AR$ 20.000", extra=btn("Pagar", "https://bit.ly/BraVoAcademyARG", "linea")), card("Socios UCON", "AR$ 14.000", extra=btn("Pagar", "https://bit.ly/BraVoAcademyUCON", "linea"))])),
 sec(titulo("Temario del curso", 'Temario <em>del curso</em>') + grilla([f'<div class="card"><p class="rotulo">{f}</p><h3>{t}</h3>{checks(it)}<p class="peque">{d}</p></div>' for f, t, it, d in CL], "g2"), "gris"),
 sec(titulo("Presentadores", 'Presentadores') + grilla([f'<div class="card persona">{img(ph, n)}<h3 style="margin-top:8px">{n}</h3><p class="rol">{pais}</p><p>{bio}</p></div>' for n, pais, bio, ph in PRES])),
 sec(titulo("Presentado y auspiciado por", 'Presentado por <em>BraVo</em>, auspiciado por', centro=True) + '<div class="marcas">' + "".join(img(f, a) for f, a in [("2021/07/Logo-Bravo-red-fondo-blanco.png", "BraVo"), ("2021/07/logoAPPro-1-1.png", "APPro ERP"), ("2021/07/logo-ucon.png", "UCON"), ("2021/07/logo-andellac-1.png", "ANDELLAC")]) + '</div>', "gris"),
], "BraVo Academy: curso de estrategia comercial para la industria del neumático.")

# ===================== LEGALES =====================
for slug, title, text, lang in LEGAL:
    P[f"{slug}.html"] = (title, [f'<section class="sec"><div class="wrap"><article class="articulo"><p class="rotulo">Legales</p><h1 style="font-size:clamp(2.2rem,5vw,3.4rem)">{title}</h1>{markup(text)}</article></div></section>'], title, "", lang)
