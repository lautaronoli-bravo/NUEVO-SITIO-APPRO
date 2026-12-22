import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "content"))
from lib2 import *
from pages_a import ERP_PLANES
from posts1 import POSTS1
from posts2 import POSTS2
from posts3 import POSTS3

P = {}

# ===================== PRECIOS =====================
DIG = ["Cotizaciones, órdenes de servicio, calendario y checklist digital", "Usuarios y vehículos ilimitados", "Recordatorios automáticos por email", "Recordatorios por WhatsApp (Meta)", "Visualización y descuento de stock precargado", "Soporte vía ticket", "SophIA (inteligencia artificial)"]
SMA = ["Módulo BMP por mail", "Campañas email", "Mi Garage / Fidelidad", "App de checklist y Scanner", "Reportes gerenciales", "Gestión de chat", "API de integración"]
VIS = ["Meta oficial", "Marketing directo", "Recordatorios personalizables por producto", "Soporte WhatsApp", "Consultoría trimestral"]
ERP_T = ["Integración CRM + ERP: clave para escalar el negocio.", "Operación 100% conectada, automática y sin errores manuales con SMART y VISION integrado."]
OFF = "30% OFF este mes en implementación estándar"


def plans(d, s, v, per, di, si, vi, promo="", dig=DIG, sma=SMA, vis=VIS, i_s="Todo DIGITAL, más:", i_v="Todo SMART, más:", erp=ERP_T, erp_card=None):
    return [("Digital", d, per, "", dig, promo, di, False), ("Smart", s, per, i_s, sma, promo, si, False),
            ("Vision", v, per, i_v, vis, "Consultoría trimestral bonificada", vi, True), erp_card or ("APPro ERP", "A cotizar", "", "", erp, "", ["Implementación: a cotizar"], False)]


REG = [
 ("ar", "Argentina", ERP_PLANES, []),  # Argentina: planes APPro ERP de la presentación comercial (dic. 2026)
 ("latam", "Otros países", '<div class="otros-paises"><h3 class="cond">Consultá el precio para tu país</h3><p>APPro ERP opera en 9 países de América Latina y España. Los planes y precios se ajustan a cada mercado por las integraciones locales (facturación, medios de pago y WhatsApp). Escribinos y te pasamos la propuesta para tu país.</p><div class="botones" style="justify-content:center">' + btn("Consultá por WhatsApp", WA) + btn("Solicitá una demo", DEMO, "linea") + '</div></div>', []),
 ("mx", "México", plans("1485 MXN + IVA", "4019 MXN + IVA", "6329 MXN + IVA", "", ["Implementación: 1039 MXN + IVA"], ["Implementación: 5628 MXN + IVA"], ["Implementación: 8862 MXN + IVA"], OFF), []),
 ("br", "Brasil", plans("441 R$ + IVA", "1150 R$ + IVA", "1790 R$ + IVA", "", ["Imp. padrão: R$ 159 + IVA", "Imp. plus: R$ 318 + IVA"], ["Imp. padrão: R$ 799 + IVA", "Imp. plus: R$ 1598 + IVA"], ["Imp. plus: R$ 2500 + IVA"], OFF,
  dig=["Módulo APPro ERP: orçamentos, OS, checklist e relatório web", "Usuários ilimitados", "Até 10.000 veículos", "Alertas automáticos e-mail", "Lembretes por WhatsApp (Meta) *", "Portal de fornecedores", "Capacitação de vendas", "Suporte via ticket"],
  sma=["Módulo BMP por e-mail", "Campanhas e lembretes", "Lembretes WhatsApp (QR)", "Minha Garagem", "Relatórios gerenciais", "Plano de fidelidade", "App Scanner Checklist"],
  vis=["Integração oficial Meta", "Lembretes e marketing direto", "WhatsApp editáveis", "Suporte via WhatsApp", "Suporte de marketing", "Custo por mensagem variável", "Consultoria mensal 1 ano"],
  i_s="Inclui tudo do DIGITAL, mais:", i_v="Inclui tudo do SMART, mais:", erp=["Integração CRM + ERP: a chave para escalar o negócio.", "Operação 100% conectada, automatizada e sem erros manuais."]),
  ["API disponível para integração avançada com ERP externo. Pagamento único de USD 2000, inclui 35 hrs.", "A ativação dos lembretes por WhatsApp, do faturamento e/ou do controle de estoque requer a Implementação Plus."]),
]

REG = [r for r in REG if r[0] != "latam"] + [r for r in REG if r[0] == "latam"]  # "Otros países" va al final

def plan_html(name, price, per, intro, items, promo, impl, pop):
    return (f'<div class="plan{" pop" if pop else ""}">' + ('<span class="badge">Popular</span>' if pop else "") + f'<h3 class="cond">{name}</h3><div><div class="precio">{price}</div>'
            + (f'<div class="peque" style="text-transform:uppercase;font-weight:800">{per}</div>' if per else "") + '</div>'
            + (f'<p style="font-weight:800">{intro}</p>' if intro else "") + checks(items) + (f'<div class="promo">{promo}</div>' if promo else "")
            + '<div class="impl">' + "<br>".join(impl) + '</div>' + btn("Contactar a un asesor", DEMO, "blanco" if pop else "linea") + '</div>')


tabs = '<div class="tabs" role="tablist" aria-label="Región">' + "".join(f'<button type="button" role="tab" data-tab="{k}" aria-selected="{"true" if k == "ar" else "false"}">{lab}</button>' for k, lab, _, _ in REG) + '</div>'
panels = "".join(f'<div role="tabpanel" data-panel="{k}"{"" if k == "ar" else " hidden"}>' + (pls if isinstance(pls, str) else '<div class="grilla carrusel" data-contador style="margin-top:0">' + "".join(plan_html(*pl) for pl in pls) + '</div>')
                 + "".join(f'<p class="peque" style="margin-top:14px">{n}</p>' for n in notes) + '</div>' for k, lab, pls, notes in REG)
TAB_JS = '''<script>
document.querySelectorAll('[data-tab]').forEach(function (b) {
  b.addEventListener('click', function () {
    var k = b.getAttribute('data-tab');
    if (k === 'br') { window.location.href = 'pt/precios.html'; return; }
    document.querySelectorAll('[data-tab]').forEach(function (x) { x.setAttribute('aria-selected', x === b ? 'true' : 'false'); });
    document.querySelectorAll('[data-panel]').forEach(function (p) { p.hidden = p.getAttribute('data-panel') !== k; });
    var c = document.querySelector('[data-panel="' + k + '"] .carrusel'); if (c) { c.scrollLeft = 0; c.dispatchEvent(new Event('scroll')); }
    var s = document.getElementById('planes'); if (s.getBoundingClientRect().top < 0) s.scrollIntoView();
  });
});
</script>'''
P["precios.html"] = ("Precios", [
 hero("Precios", '<span class="pre">El mejor sistema,</span>al <em>mejor precio</em>', "Diseñados para cada etapa de crecimiento de tu centro de servicios. Todos los precios publicados son sin impuestos (IVA no incluido).", solo=True),
 sec('<div class="tabs-fijas">' + tabs + '</div>' + panels + '<p class="peque" style="margin-top:28px">Los precios varían por regiones debido a las diferentes integraciones con fuentes de datos locales y normativas de uso de datos.</p>', "gris", id_="planes"),
 sec(dos(titulo("El sistema", 'Así se ve <em>APPro ERP</em>', "Órdenes, cotizaciones, cobros y clientes en la misma plataforma, en todos los planes. Te lo mostramos en una demo con los datos de tu taller.")
         + botones(btn("Solicitá una demo", DEMO), btn("Conocé APPro ERP", "appro-erp.html", "linea")),
         collage([("img/erp-ordenes-zoom.jpg", "Gestión de órdenes en APPro ERP"), ("img/erp-precios-pago.jpg", "Precios de la cotización según la forma de pago"), ("img/tab-reportes.jpg", "Tablero de ventas de APPro ERP"), ("img/tab-fidelizacion.jpg", "Fidelización de clientes en APPro ERP")],
                 [("img/app-checklist.jpg", "Checklist en la app"), ("img/app-acciones.jpg", "Acciones de la orden en la app"), ("img/app-firma.jpg", "Firma del cliente en la app")],
                 "Capturas de APPro ERP en la computadora y en la app del celular")), "gris"),
], "Planes APPro ERP para Argentina (Digital+, Smart, Vision y Corporativo) y planes Digital, Smart y Vision para México y Brasil.", TAB_JS)

# ===================== CASOS =====================
P["casos-de-exito.html"] = ("Casos de éxito", [
 hero("Casos de éxito", '<span class="pre">Historias reales de talleres</span>que <em>crecieron</em> con APPro ERP',
      "Conocé cómo estos negocios lograron aumentar su facturación, digitalizar y automatizar sus procesos, y fidelizar clientes.",
      btn("Solicitá una demo gratis", DEMO) + btn("Consultá por WhatsApp", WA, "linea"), yt("7_qS0Iu5GoM", "Casos de éxito APPro ERP")),
 sec('<div class="grilla g2">' + yt("AS2PSXJ6_N8", "Caso de éxito") + yt("HfkAqXnw32I", "Caso de éxito") + '</div>', "chica"),
 sec(dos(titulo("Marsili", 'Cómo Marsili elevó sus ventas <em>enviando WhatsApp</em> en fechas clave', "Descubrí cómo Marsili logró potenciar sus ventas al conectar estratégicamente con sus clientes a través de WhatsApp durante fechas comerciales importantes. Una estrategia sencilla, efectiva y escalable."), yt("sUBCGhfJHWw", "Caso Marsili")), "gris"),
 sec(dos(titulo("Stop and Go", 'De lo manual a lo digital: cómo Stop and Go <em>transformó su negocio</em> al 100%', "Eduar Castaño, dueño de Stop and Go, cuenta cómo lograron digitalizar su centro de servicio desde cero con APPro ERP. Hoy, su taller funciona sin papel, con procesos automatizados, mayor fidelización de clientes y una atención más ágil y profesional."), yt("nJEBqm6IzA0", "Caso Stop and Go"), inv=True)),
 sec(dos(titulo("Lo que dicen nuestros clientes", 'Lo que dicen <em>nuestros clientes</em>', "Un resumen de diferentes talleres que ya confían en APPro IA 2.5. Escuchá cómo mejoraron su facturación, agilizaron inspecciones y generaron más confianza con sus clientes.") + botones(btn("Ver testimonios", "testimonios.html", "linea")), yt("uxbmjbFbdlU", "Testimonios")), "gris"),
 sec(grilla([stat("60%", "Incremento de facturación mensual"), stat("40%", "De los clientes que compraron vuelven"), stat("100%", "Aumento de cotizaciones")]), "azul"),
 sec(dos(titulo("Tu turno", '¿Querés ser nuestro <em>próximo caso de éxito</em>?') + botones(btn("Solicitá una demo gratis", DEMO), btn("Consultá por WhatsApp", WA, "linea")), img("2025/08/Diseno-sin-titulo-1.gif", "APPro ERP en acción"))),
], "Historias reales de talleres que crecieron con APPro ERP.")

# ===================== QUIÉNES SOMOS =====================
def persona(nombre, rol, bio, foto):
    return f'<div class="card persona">{img(foto, nombre)}<h3 style="margin-top:8px">{nombre}</h3><p class="rol">{rol}</p><p>{bio}</p></div>'

POS = "Especialista en posventa de APPro ERP, acompaña a los talleres en la implementación y uso efectivo del sistema. Capacita a los equipos, resuelve consultas técnicas y garantiza que cada cliente aproveche al máximo las herramientas del sistema para digitalizar y automatizar sus órdenes de trabajo."
FUND = [("Paola M. Marotta", "Cofundadora", "Ex Customer Experience Nissan USA y Planning and Analytics Bridgestone Argentina.", "2021/06/PMM.jpeg"),
        ("Ignacio Minardi", "Cofundador", "Serial entrepreneur and business developer.", "2021/06/IM-300x300.jpeg"),
        ("Matías Borges", "Cofundador", "Ex Sales and Marketing Executive in Bridgestone LATAM.", "2021/06/MB2-1.jpeg"),
        ("Eduardo Minardi", "Advisor", "BraVo´s Head of Advisory Board. Ex Executive Officer Bridgestone Japan, Chairman Americas, USA, Chairman EMEA.", "2021/06/EM-480x480.jpeg")]
COL = [("Antonella D’Alessandro", "Líder de posventa", "Con amplia experiencia en posventa, acompaña a los clientes en la implementación y uso eficiente de APPro ERP en su día a día.", "2025/07/fotos-de-perfil-3-980x980.png"),
       ("Carolina Dieguez", "Líder SDR y comercial", "Especialista en preventa y desarrollo comercial, conecta talleres con soluciones tecnológicas para digitalizar su gestión.", "2024/12/1725442779754.jpg"),
       ("Sandra Soliz", "Administración y finanzas", "Encargada de la gestión administrativa y financiera, asegura el buen funcionamiento interno de la empresa.", "2025/07/WhatsApp-Image-2025-07-18-at-8.10.43-AM-1.jpeg"),
       ("Emilio Diaz Gerea", "Ejecutivo comercial", "Especialista en ventas para el mercado mexicano, asesora a talleres en la incorporación de soluciones tecnológicas para su gestión diaria.", "2024/12/1681145294755.jpg"),
       ("Patricio Zanna", "Ejecutivo comercial", "Responsable de ventas en la región LATAM, conecta centros de servicio con herramientas digitales para optimizar sus procesos.", "2024/12/1695215601326.jpg"),
       ("Esperanza Wolf", "SDR", "Responsable de ventas en la región LATAM, conecta centros de servicio con herramientas digitales para optimizar sus procesos.", "2025/07/fotos-de-perfil-6-980x980.png"),
       ("Martina Basile", "Posventa", POS, "2024/12/1713223552966.jpg"),
       ("Iván Biscaldi", "Ejecutivo posventa", POS, "2025/07/fotos-de-perfil-4-980x980.png"),
       ("Ludmila Celeste", "Posventa", POS, "2025/07/WhatsApp-Image-2025-07-17-at-10.23.20-AM-980x1034.jpeg"),
       ("Lautaro Noli", "Ejecutivo posventa y administrativo", "Combina su rol en posventa con tareas administrativas clave para el funcionamiento interno de APPro ERP. Brinda soporte a los clientes en el uso del sistema y colabora con la gestión operativa.", "2025/07/fotos-de-perfil-5-980x980.png"),
       ("Tomas Pino", "SDR", "Identifica y califica nuevas oportunidades comerciales, asesorando a talleres sobre cómo optimizar su gestión a través de la tecnología de APPro ERP.", "2025/09/WhatsApp-Image-2025-09-01-at-10.43.37-AM-1.jpeg"),
       ("Mariela Jofré", "SDR", "Especialista en contacto inicial con talleres, detecta sus necesidades y los guía en el camino hacia la digitalización de sus procesos con nuestra plataforma.", "2025/09/IMG_20250820_1132552612-1.jpg"),
       ("Joselina Izurieta", "SDR", "Identifica y califica nuevas oportunidades comerciales, asesorando a talleres sobre cómo optimizar su gestión a través de la tecnología de APPro ERP.", "2026/02/Jose-sin-logo-980x980.png"),
       ("Agustina Tettamanzi", "Ejecutiva de marketing", "Desarrolla estrategias de marketing digital orientadas al sector automotriz, creando contenido y campañas que impulsan la adopción tecnológica de APPro ERP.", "2024/12/1731347375534.jpg"),
       ("Melina Orlandi", "Ejecutiva de marketing", "Especialista en comunicación digital, trabaja en la difusión de APPro ERP a través de contenidos y estrategias que conectan con talleres en proceso de transformación digital.", "2024/12/1732800104448.jpg")]
PART = [("Richard Suarez", "Partner Brasil", "Consultor de negocios especializado en la industria automotriz en la región de Brasil.", "2025/07/richard.jpg"),
        ("Sergio Prada", "Partner Colombia", "Consultor de negocios especializado en la industria automotriz en la región de Colombia.", "2025/07/1749951427532.jpg"),
        ("Alexander Montanaro", "Partner Costa Rica", "Consultor de negocios especializado en la industria automotriz en la región de Costa Rica.", "2025/07/1594601411000.jpg"),
        ("Marcia Videla", "Partner estratégico", "Lidera todas las acciones de marketing y comunicación a través de su agencia especializada. Desde estrategia digital hasta producción creativa, trabajamos de forma integrada para potenciar la marca y el crecimiento del negocio automotriz.", "2025/07/1581077560067.jpg"),
        ("Berenice López", "Partner México", "Consultora de negocios especializada en la industria automotriz en la región de México.", "2025/09/1603739099426.jpeg")]
P["quienes-somos.html"] = ("Quiénes somos", [
 hero("Quiénes somos", '<span class="pre">Un equipo con</span><em>trayectoria</em> en el rubro', "Nuestro equipo está conformado por recursos humanos con amplia trayectoria en el rubro: hemos asesorado a más de 500 empresas de posventa automotriz.", solo=True),
 sec(titulo("Fundadores", 'Quienes <em>lideran</em> BraVo') + grilla([persona(*x) for x in FUND])),
 sec(titulo("Colaboradores", 'El equipo detrás de <em>cada implementación</em>') + grilla([persona(*x) for x in COL]), "gris"),
 sec(titulo("Partners", 'Presencia <em>en la región</em>') + grilla([persona(*x) for x in PART]) + '<div class="botones" style="margin-top:32px">' + btn("Quiero ser partner", "partner.html", "linea") + '</div>'),
], "El equipo de BraVo y APPro ERP: fundadores, colaboradores y partners.")

# ===================== PARTNER =====================
P["partner.html"] = ("Convertite en partner comercial", [
 hero("Programa de partners", '<span class="pre">Unite a nuestro programa de</span><em>Partner Comercial</em> con BraVo',
      "Podés promocionar APPro ERP conectándonos con posibles clientes para que concretemos la venta y así obtengas tus comisiones. ¿Buscás una oportunidad emocionante para incrementar tus ingresos? ¡Colaborá con nosotros y llevá tus leads a BraVo!",
      btn("Contactanos", "#form-partner"), img("2024/07/Grupo-247.jpg", "Partner comercial BraVo")),
 sec(titulo("¿Qué ofrecemos?", '¿Qué <em>ofrecemos</em>?')
     + grilla([card_num("01", "Soporte integral", "Nuestro equipo comercial se encargará de trabajar tus leads, y vos tendrás el apoyo necesario para cerrar cada venta."),
               card_num("02", "Comisiones atractivas", "Ganá comisiones por cada venta realizada a partir de tus leads."),
               card_num("03", "Reuniones periódicas", "Mantenete al día con reuniones regulares para revisar el avance de cada lead y optimizar estrategias."),
               card_num("04", "Servicios completos", "BraVo se encarga de la implementación de sistemas, atención al cliente y más, asegurando que tus clientes reciban el mejor servicio."),
               card_num("05", "Sin exclusividad", "Trabajá con nosotros y otras oportunidades: ¡no hay límites para tus ingresos!", True)], "g3"), "gris"),
 sec(dos(titulo("Como partner podrás", 'Contactanos hoy y empezá a <em>construir un futuro exitoso</em> con BraVo')
         + checks(["Ofrecer el sistema APPro ERP a centros de servicio, talleres y llanteras.", "Recibir comisiones atractivas por cada licencia vendida.", "Contar con soporte de implementación y marketing brindado por BraVo.", "Trabajar junto a nuestro equipo comercial para asegurar el éxito de cada venta."])
         + '<p style="margin-top:22px">Nuestro equipo está conformado por recursos humanos con amplia trayectoria en el rubro: hemos asesorado a más de 500 empresas de posventa automotriz en países de LATAM.</p>' + '<div class="botones" style="margin-top:18px">' + btn("Conocé al equipo", "quienes-somos.html", "linea") + '</div>',
         contacto("Quiero ser partner", "Escribinos por WhatsApp o agendá una reunión con nuestro equipo comercial y empezá a ganar comisiones.")), id_="form-partner"),
], "Programa de partners comerciales de BraVo: promocioná APPro ERP y ganá comisiones.")

# ===================== BLOG + NOTAS =====================
POSTS = POSTS1 + POSTS2 + POSTS3
cards = "".join(f'<a class="post-card" href="blog-{p["slug"]}.html">{img(p["img"], p["title"])}<div><p class="rotulo">{p["date"]}</p><h3>{esc(p["title"])}</h3></div></a>' for p in POSTS)
P["blog.html"] = ("Blog", [
 hero("Blog · Novedades", '<span class="pre">Novedades de</span><em>APPro ERP</em>', "Nuevas funcionalidades, lanzamientos y casos para sacarle más provecho a tu centro de servicios.", solo=True),
 sec(f'<div class="grilla g3">{cards}</div>', "gris"),
], "Novedades y nuevas funcionalidades de APPro ERP.")
for p in POSTS:
    media = (yt(p["yt"], p["title"]) if p.get("yt") else "")
    extra = img(p["extra_img"], p["title"], "portada") if p.get("extra_img") else ""
    body = (f'<section class="sec"><div class="wrap"><article class="articulo"><p class="rotulo"><a href="blog.html" style="text-decoration:none">Blog</a> · {p["date"]}</p>'
            f'<h1 style="font-size:clamp(2.2rem,5vw,3.6rem)">{esc(p["title"])}</h1>{img(p["img"], p["title"], "portada")}{markup(p["body"])}{extra}{media}'
            f'<div class="botones" style="margin-top:28px">{btn("Solicitá una demo", DEMO)}{btn("Solicitar reunión", CAL, "linea")}{btn("Volver al blog", "blog.html", "linea")}</div></article></div></section>')
    P[f'blog-{p["slug"]}.html'] = (p["title"], [body], p["title"])

# ===================== DEMO / GRACIAS / LOGIN =====================
P["solicitud-de-demo.html"] = ("Solicitud de demo", [
 f'<section class="hero">{RUEDA.format(c="#002B49")}<div class="wrap"><div><p class="rotulo">Demo gratis</p><h1 style="margin-top:14px"><span class="pre">Solicitá una</span><em>demo gratis</em></h1><p class="bajada">Te mostramos APPro ERP funcionando en un centro de servicios como el tuyo.</p><div style="margin-top:22px">'
 + checks(["Órdenes de servicio, cotizaciones y checklist digital", "App móvil con ScanPro y SophIA", "Recordatorios automáticos por WhatsApp y email"]) + '</div></div>'
 + contacto("Solicitá una demo gratis", "Elegí día y horario en nuestra agenda, o escribinos por WhatsApp y coordinamos la demo.", "Agendá tu demo") + '</div></section>',
], "Solicitá una demo gratis de APPro ERP para tu centro de servicios.")

P["gracias.html"] = ("Gracias por tu contacto", [
 hero("Registro recibido", '<span class="pre">Gracias por</span>tu <em>contacto</em>', "Te compartimos la demo de prueba gratis por 30 días. Los datos de acceso te llegan por email.",
      btn("Solicitar reunión", CAL) + btn("Escribinos por WhatsApp", "https://wa.me/5491141889097", "linea"), solo=True,
      extra='<p style="margin-top:14px">Para solicitar una reunión con un comercial, hacé clic en el botón y elegí día y horario. También podés escribirnos a <a href="mailto:autopartespro@bravosm.com">autopartespro@bravosm.com</a>.</p>'),
 sec(dos(titulo("Videos", 'Mirá las funcionalidades <em>del sistema</em>', "Podés ver algunos videos de las funcionalidades del sistema en nuestro canal de YouTube.") + botones(btn("Ingresar a APPro ERP", "login.html", "linea"), btn("Ver tutoriales", "videos-tutoriales.html", "linea")), yt("wPipWvVlAp4", "APPro ERP")), "gris"),
], "Gracias por tu contacto.")

P["login.html"] = ("Ingresar a APPro ERP", [
 hero("Clientes", '<span class="pre">Ingresar a</span>APPro <em>ERP</em>', "Accedé a APPro ERP con tu usuario y contraseña.", btn("Ingresar a APPro ERP", SISTEMA) + btn("Ver tutoriales", "videos-tutoriales.html", "linea"), solo=True),
], "Ingresá a APPro ERP.")
