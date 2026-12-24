import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "content"))
from lib2 import *
from pages_c import TESTIMONIOS, RAU_L
from pages_a import asi_se_ve, EVENTOS_BR, EVENTOS_ES, ENCUENTRO_FINA, ERP_PLANES_BR, ERP_PLANES, ERP_PLANES_MX, ERP_PLANES_LATAM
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
 ("latam", "Otros países", ERP_PLANES_LATAM, []),  # Otros países: Software de Argentina en USD (TC 1.550), Soporte e implementación a cotizar
 ("mx", "México", ERP_PLANES_MX, []),  # México: planes APPro ERP de la presentación comercial de México (dic. 2026)
 ("br", "Brasil", ERP_PLANES_BR, []),  # Brasil: planes de la presentación comercial de Brasil (dic. 2026)
]

REG = [r for r in REG if r[0] != "latam"] + [r for r in REG if r[0] == "latam"]  # "Otros países" va al final

def plan_html(name, price, per, intro, items, promo, impl, pop):
    return (f'<div class="plan{" pop" if pop else ""}">' + ('<span class="badge">Popular</span>' if pop else "") + f'<h3 class="cond">{name}</h3><div><div class="precio">{price}</div>'
            + (f'<div class="peque" style="text-transform:uppercase;font-weight:800">{per}</div>' if per else "") + '</div>'
            + (f'<p style="font-weight:800">{intro}</p>' if intro else "") + checks(items) + (f'<div class="promo">{promo}</div>' if promo else "")
            + '<div class="impl">' + "<br>".join(impl) + '</div>' + btn("Contactar a un asesor", DEMO, "blanco" if pop else "linea") + '</div>')


tabs = '<div class="tabs" role="tablist" aria-label="Región">' + "".join(f'<button type="button" role="tab" data-tab="{k}" aria-selected="{"true" if k == "ar" else "false"}">{lab}</button>' for k, lab, _, _ in REG) + '</div>'
panels = "".join(f'<div role="tabpanel" data-panel="{k}"{"" if k == "ar" else " hidden"}>' + (pls if isinstance(pls, str) else '<div class="grilla carrusel" data-contador style="margin-top:0">' + "".join(plan_html(*pl) for pl in pls) + '</div>')
                 + "".join(f'<p class="peque" style="margin-top:14px">{n}</p>' for n in notes) + (partner("br") if k == "br" else "") + '</div>' for k, lab, pls, notes in REG)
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
 asi_se_ve(botones(btn("Solicitá una demo", DEMO), btn("Conocé APPro ERP", "appro-erp.html", "linea"))),
], "Planes APPro ERP para Argentina (Digital+, Smart, Vision y Corporativo) y planes Digital, Smart y Vision para México y Brasil.", TAB_JS)

# ===================== CASOS =====================
# ---- Casos destacados (arriba de Casos de éxito, en español y portugués), cada uno con la bandera de su país ----
# Logos y foto de cada sitio: rioclaropneus.com.br (logo y tienda de Betim), milla.com.ar (logo), polyllantas.com (logo).
# Fotos de sucursal de Milla y Polyllantas: provistas por BraVo. Nombrar a los clientes solo en estos casos (lo pidió BraVo).
def caso(pais_flag, pais, rot, h2, baj, texto, items, media, fondo="", inv=False, logo=""):
    return sec(dos((logo or "") + f'<p class="caso-pais">{pais_flag}<span>{pais}</span></p>' + titulo(rot, h2, baj)
                   + f'<p>{texto[0]}</p>' + checks(items) + (f'<p>{texto[1]}</p>' if len(texto) > 1 else ""), media), "caso")

def alternar(casos):
    """Fondo gris e imagen a la izquierda en los pares; fondo blanco e imagen a la derecha en los impares.
    apply.py repite esta regla en pt/ después de reordenar (Rio Claro primero)."""
    out = []
    for i, (slug, html) in enumerate(casos):
        html = html.replace('<section class="sec caso"', f'<section data-caso="{slug}" class="sec caso{" gris" if i % 2 == 0 else ""}"', 1)
        if i % 2: html = html.replace('<div class="dos">', '<div class="dos inv">', 1)
        out.append(html)
    return "".join(out)

def logo_panel(src, alt):
    return f'<div class="caso-logo-panel">{img(src, alt)}</div>'

CASO_RIO_CLARO = caso(FLAG_BR, "Brasil", "Caso de éxito", 'Rio Claro Pneus: implementación exitosa <em>en el tiempo previsto</em>',
    "Rio Claro Pneus, red de centros de neumáticos y servicios en Brasil, completó la implementación de APPro ERP dentro del plazo establecido.",
    ["El trabajo en equipo entre Rio Claro y BraVo permite actualizar el sistema de forma permanente según las necesidades de la operación.",
     "Un progreso continuo que va a permitir cumplir los objetivos de la operación y mejorar las ventas y la rentabilidad."],
    ["Inicio de la operación: la parte comercial y administrativa esencial.", "Expansión: fidelización y marketing.", "Siguiente paso: uso de datos con inteligencia artificial."],
    img("img/casos/rio-claro-loja.jpg", "Tienda de Rio Claro Pneus en Betim, Brasil", "caso-foto"), "gris",
    logo='<p class="caso-logo"><img src="img/casos/rio-claro-logo.svg" alt="Rio Claro Pneus" width="1363" height="285" class="solo-claro" loading="lazy"><img src="img/casos/rio-claro-logo-blanco.svg" alt="Rio Claro Pneus" width="1363" height="285" class="solo-oscuro" loading="lazy"></p>')

CASO_MILLA = caso(FLAG_AR, "Argentina", "Caso de éxito", 'Milla: más de 10 años <em>con APPro ERP</em>',
    "Milla, una de las redes y distribuidoras de neumáticos más importantes de Argentina, usa APPro ERP desde hace más de 10 años.",
    ["Hoy no usa solo APPro ERP: ya avanza con BraVo Boxes para aprovechar al máximo los beneficios de la inteligencia artificial y optimizar los procesos de la empresa."],
    ["Más de 10 años con APPro ERP.", "Red y distribución de neumáticos en Argentina.", "BraVo Boxes: inteligencia artificial aplicada a los procesos."],
    img("img/casos/milla-sucursal.jpg", "Sucursal de Milla en Argentina", "caso-foto"), "", True,
    logo='<p class="caso-logo">' + img("img/casos/milla-logo.png", "Milla, soluciones para tu vehículo", "logo-claro") + '</p>')

CASO_POLYLLANTAS = caso(FLAG_MX, "México", "Caso de éxito", 'Polyllantas: más servicios con el <em>checklist digital</em>',
    "Polyllantas, una de las llanteras más destacadas de la Ciudad de México, usa APPro ERP desde hace más de 5 años.",
    ["El equipo usa el checklist vehicular en detalle en cada visita para detectar lo que necesita el vehículo y aumentar los servicios."],
    ["Más de 5 años con APPro ERP.", "Llantera destacada de la Ciudad de México.", "Checklist detallado en cada vehículo para vender más servicios."],
    img("img/casos/polyllantas-sucursal.jpg", "Sucursal de Polyllantas en Azcapotzalco, Ciudad de México", "caso-foto"), "gris",
    logo='<p class="caso-logo">' + img("img/casos/polyllantas-logo.png", "Polyllantas Servicios", "logo-claro") + '</p>')

# Logo de Fazio: de grupofazio.com.ar.
FAZIO_LOGO = '<p class="caso-logo">' + img("img/casos/fazio-logo.png", "Fazio", "logo-claro") + '</p>'
CASO_FAZIO = caso(FLAG_AR, "Argentina", "Caso de éxito", 'Fazio: tecnología para <em>la excelencia</em>',
    "Fazio, centro de servicios de neumáticos destacado por la calidad de su atención, fue pionero en sumar tecnología con APPro ERP en el área comercial, en la técnica y en el marketing.",
    ["Es un ejemplo de cómo buscar la optimización del negocio a través de la tecnología, sin dejar de lado la excelencia en la atención."],
    ["Pionero en incorporar tecnología al taller.", "APPro ERP en el área comercial, técnica y de marketing.", "Atención de calidad como sello del negocio."],
    img("img/casos/fazio-sucursal.jpg", "Centro de servicios Fazio en Argentina", "caso-foto"), "", True,
    logo=FAZIO_LOGO)

CASO_MICHELIN = caso(FLAG_MX, "México", "Caso de éxito", 'Michelin México: <em>Sistema Michelin CRM</em> para sus Car Center',
    "Los Car Center de Michelin México usan el Sistema Michelin CRM, con la tecnología de APPro ERP, para fidelizar a sus clientes a través de la inspección profesional de los vehículos.",
    ["Además de las herramientas de comunicación directa, la red empieza a usar fuertemente la app para el registro y diagnóstico detallado de cada vehículo, con fotos, videos y reportes profesionales para el cliente, acompañados de una estrategia de posventa. En la foto, Tersa Llantas, parte de la red de clientes de Michelin México."],
    ["Fidelización con inspección profesional del vehículo.", "Diagnóstico en la app con fotos, videos y reportes.", "Estrategia de posventa y comunicación directa."],
    img("img/casos/michelin-tersa.jpg", "Tersa Llantas, cliente de la red Michelin México", "caso-foto"), "gris",
    logo='<p class="caso-logo">' + img("img/casos/michelin-logo.png", "Michelin", "logo-michelin") + '</p>')

# Rau Motors (Bolivia): datos del testimonio de Noelia Rau (pages_c.py) y de raumotors.com (sucursales y servicios). Foto y logo provistos por BraVo (patentes difuminadas).
CASO_RAU = caso(FLAG_BO, "Bolivia", "Caso de éxito", 'Rau Motors: más facturación con <em>CRM y checklist</em>',
    "Rau Motors, centro de servicio automotriz de Santa Cruz de la Sierra (Bolivia) con dos sucursales, Norte y Central, ofrece servicio express, mecánica, chapa y pintura y electricidad. Con APPro ERP vende más servicios y artículos, da a cada cliente un trato automatizado y personalizado y lo mantiene informado con el portal Mi Garage.",
    ["<q>El CRM de APPro nos ha permitido subir nuestra facturación, generando más ventas de servicios y de artículos en nuestras empresas.</q> <strong>Noelia Rau</strong>, Rau Motors."],
    RAU_L,
    img("img/casos/rau-motors.jpg", "Equipo de Rau Motors frente a su taller en Bolivia", "caso-foto"), "",
    logo='<p class="caso-logo">' + img("img/casos/rau-logo.png", "Rau Motors", "logo-rau") + '</p>')

# La Esquina del Neumático (Argentina) y Astrollantas (México): textos que pasó BraVo; fotos de sucursal provistas por BraVo (patentes difuminadas); logos de laesquinadelneumatico.com.ar y astrollantas.com.
CASO_ESQUINA = caso(FLAG_AR, "Argentina", "Caso de éxito", 'La Esquina del Neumático: <em>a la vanguardia</em> de la innovación',
    "La Esquina del Neumático, Pirelli Performance Center de Argentina, está a la vanguardia de la innovación con APPro ERP: implementa procesos, genera servicios adicionales y usa inteligencia artificial.",
    ["Cada visita al taller es una oportunidad: los procesos ordenados y los datos del sistema ayudan a ofrecer el servicio justo en el momento justo."],
    ["Procesos implementados en el taller.", "Generación de servicios adicionales en cada visita.", "Uso de inteligencia artificial aplicada al negocio."],
    img("img/casos/esquina-sucursal.jpg", "La Esquina del Neumático, Pirelli Performance Center en Argentina", "caso-foto"), "",
    logo='<p class="caso-logo">' + img("img/casos/esquina-logo.png", "La Esquina del Neumático", "logo-claro logo-esquina") + '</p>')

CASO_ASTROLLANTAS = caso(FLAG_MX, "México", "Caso de éxito", 'Astrollantas: control de gestión <em>en sus sucursales</em>',
    "Astrollantas, centro de llantas y servicio automotriz de México, usa APPro ERP para el control de gestión de sus sucursales y la fidelización de sus clientes.",
    ["Con la información de todas las sucursales en un mismo sistema, la dirección decide con datos y cada cliente recibe un seguimiento personalizado."],
    ["Control de gestión de cada sucursal en una sola pantalla.", "Ventas, servicios y operación al día.", "Fidelización con recordatorios y seguimiento posventa."],
    img("img/casos/astrollantas-sucursal.jpg", "Sucursal de Astrollantas en México", "caso-foto"), "",
    logo='<p class="caso-logo">' + img("img/casos/astrollantas-logo.png", "Astrollantas, desde 1970", "logo-claro") + '</p>')

# La Guaca (Costa Rica): texto que pasó BraVo y datos de guacarepuestos.cr (historia, agencias y Guaca Servicio); foto y logo (Guaca Service) provistos por BraVo, patente difuminada.
CASO_GUACA = caso(FLAG_CR, "Costa Rica", "Caso de éxito", 'La Guaca: autopartes y sucursales <em>centralizadas</em>',
    "La Guaca (Guaca Repuestos), empresa costarricense de repuestos nacida en 1978 en San José, tiene 18 agencias en todo Costa Rica y su centro de servicios multimarca Guaca Servicio en nueve de ellas. Gestiona sus autopartes y sus sucursales de forma centralizada desde APPro ERP.",
    ["Con la venta de repuestos y el mantenimiento automotriz en un mismo sistema, cada sucursal trabaja con la misma información y la dirección ve toda la operación en un solo lugar."],
    ["Gestión de autopartes centralizada.", "18 agencias en un solo sistema.", "Venta de repuestos y taller Guaca Servicio conectados."],
    img("img/casos/guaca-sucursal.jpg", "Guaca Service, de La Guaca, en Costa Rica", "caso-foto"), "",
    logo='<p class="caso-logo">' + img("img/casos/guaca-logo.png", "Guaca Service, mantenimiento automotriz", "logo-guaca") + '</p>')

P["casos-de-exito.html"] = ("Casos de éxito", [
 hero("Casos de éxito", '<span class="pre">Historias reales de talleres</span>que <em>crecieron</em> con APPro ERP',
      "Conocé cómo estos negocios lograron aumentar su facturación, digitalizar y automatizar sus procesos, y fidelizar clientes.",
      btn("Solicitá una demo gratis", DEMO) + btn("Consultá por WhatsApp", WA, "linea"), solo=True),
 # Español: Milla, Polyllantas, Fazio, Michelin, Rau Motors, La Esquina del Neumático, Astrollantas, La Guaca y Rio Claro. En pt/, apply.py pone Rio Claro primero.
 alternar([("milla", CASO_MILLA), ("polyllantas", CASO_POLYLLANTAS), ("fazio", CASO_FAZIO), ("michelin", CASO_MICHELIN), ("rau", CASO_RAU), ("esquina", CASO_ESQUINA), ("astrollantas", CASO_ASTROLLANTAS), ("guaca", CASO_GUACA), ("rio-claro", CASO_RIO_CLARO)]),
 TESTIMONIOS,
 sec(grilla([stat("60%", "Incremento de facturación mensual"), stat("40%", "De los clientes que compraron vuelven"), stat("100%", "Aumento de cotizaciones")]), "azul"),
 sec(dos(titulo("Tu turno", '¿Querés ser nuestro <em>próximo caso de éxito</em>?') + botones(btn("Solicitá una demo gratis", DEMO), btn("Consultá por WhatsApp", WA, "linea")), img("2025/08/Diseno-sin-titulo-1.gif", "APPro ERP en acción"))),
], "Historias reales de talleres que crecieron con APPro ERP.")

# ===================== QUIÉNES SOMOS =====================
def persona(nombre, rol, bio, foto):
    return f'<div class="card persona">{img(foto, nombre)}<h3 style="margin-top:8px">{nombre}</h3><p class="rol">{rol}</p><p>{bio}</p></div>'

POS = "Especialista en posventa de APPro ERP, acompaña a los talleres en la implementación y uso efectivo del sistema. Capacita a los equipos, resuelve consultas técnicas y garantiza que cada cliente aproveche al máximo las herramientas del sistema para digitalizar y automatizar sus órdenes de trabajo."
FUND = [("Paola M. Marotta", "Cofundadora", "Ex Customer Experience Nissan USA y Planning and Analytics Bridgestone Argentina.", "2021/06/PMM.jpeg"),
        ("Ignacio Minardi", "Cofundador", "Serial entrepreneur and business developer.", "2021/06/IM-300x300.jpeg"),
        ("Matías Borges", "Cofundador", "Ex Sales and Marketing Executive in Bridgestone LATAM.", "img/equipo/matias-borges.jpg"),
        ("Eduardo Minardi", "Advisor", "BraVo´s Head of Advisory Board. Ex Executive Officer Bridgestone Japan, Chairman Americas, USA, Chairman EMEA.", "2021/06/EM-480x480.jpeg")]
COL = [("Antonella D’Alessandro", "Líder de posventa", "Con amplia experiencia en posventa, acompaña a los clientes en la implementación y uso eficiente de APPro ERP en su día a día.", "2025/07/fotos-de-perfil-3-980x980.png"),
       ("Carolina Dieguez", "Líder SDR y comercial", "Especialista en preventa y desarrollo comercial, conecta talleres con soluciones tecnológicas para digitalizar su gestión.", "2024/12/1725442779754.jpg"),
       ("Sandra Soliz", "Administración y finanzas", "Encargada de la gestión administrativa y financiera, asegura el buen funcionamiento interno de la empresa.", "2025/07/WhatsApp-Image-2025-07-18-at-8.10.43-AM-1.jpeg"),
       ("Emilio Diaz Gerea", "Ejecutivo comercial", "Especialista en ventas para el mercado mexicano, asesora a talleres en la incorporación de soluciones tecnológicas para su gestión diaria.", "2024/12/1681145294755.jpg"),
       ("Patricio Zanna", "Ejecutivo comercial", "Responsable de ventas en la región LATAM, conecta centros de servicio con herramientas digitales para optimizar sus procesos.", "2024/12/1695215601326.jpg"),
       ("Esperanza Wolf", "SDR", "Responsable de ventas en la región LATAM, conecta centros de servicio con herramientas digitales para optimizar sus procesos.", "2025/07/fotos-de-perfil-6-980x980.png"),
       ("Martina Basile", "Posventa", POS, "2024/12/1713223552966.jpg"),
       ("Ludmila Celeste", "Posventa", POS, "2025/07/WhatsApp-Image-2025-07-17-at-10.23.20-AM-980x1034.jpeg"),
       ("Lautaro Noli", "Ejecutivo posventa y administrativo", "Combina su rol en posventa con tareas administrativas clave para el funcionamiento interno de APPro ERP. Brinda soporte a los clientes en el uso del sistema y colabora con la gestión operativa.", "2025/07/fotos-de-perfil-5-980x980.png"),
       ("Mariela Jofré", "SDR", "Especialista en contacto inicial con talleres, detecta sus necesidades y los guía en el camino hacia la digitalización de sus procesos con nuestra plataforma.", "2025/09/IMG_20250820_1132552612-1.jpg")]
P["quienes-somos.html"] = ("Quiénes somos", [
 hero("Quiénes somos", '<span class="pre">Un equipo con</span><em>trayectoria</em> en el rubro', "Nuestro equipo está conformado por recursos humanos con amplia trayectoria en el rubro: hemos asesorado a más de 500 empresas de posventa automotriz.", solo=True),
 sec(titulo("Fundadores", 'Quienes <em>lideran</em> BraVo') + grilla([persona(*x) for x in FUND])),
 sec(titulo("Colaboradores", 'El equipo detrás de <em>cada implementación</em>') + grilla([persona(*x) for x in COL]), "gris"),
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
# Nota solo para Brasil (se oculta en el blog en español y queda noindex en español): novedades de APPro ERP Brasil.
# Fuente: video "Novidades e Lançamentos do Sistema APPro ERP Brasil" (R9mjCisGMaY). No se nombra a ningún cliente.
NOTA_BR = dict(slug="novedades-appro-erp-brasil", title="Novedades y lanzamientos de APPro ERP Brasil", date="Diciembre 2026",
      img="img/blog-pt/novidades-brasil.jpg", yt="R9mjCisGMaY", solo_pt=True, body="""APPro ERP suma cuatro novedades para los centros de servicio de Brasil: alta de clientes por CNPJ, dirección automática por CEP, acceso rápido al PDF de la nota fiscal y fotos dentro de la cotización.
# 1. Alta de clientes por CNPJ
El alta de personas jurídicas ahora se completa sola con la consulta pública del CNPJ.
- En la búsqueda de clientes, escribí el CNPJ o el nombre de la empresa.
- Si no está cargada, hacé clic en el botón + para crear el cliente.
- En el campo CPF/CNPJ, ingresá el CNPJ y hacé clic en la lupa.
- Si el documento es válido, el formulario se completa con los datos públicos: razón social, nombre de fantasía, teléfono, email, calle, número y CEP.
Solo queda revisar los datos, completar lo que falte y guardar la ficha.
!img/pt/cliente-cnpj.jpg|Alta de cliente con los datos completados por la consulta del CNPJ
# 2. Dirección automática por CEP
- En el campo CEP, escribí el CEP del cliente o de la empresa.
- Hacé clic en la lupa que está al lado.
- El sistema consulta los datos públicos y completa la dirección.
Solo hay que revisar la dirección y cargar el número y el complemento.
!img/pt/endereco-cep.jpg|Ficha del cliente con la búsqueda de dirección por CEP
# 3. PDF de la nota fiscal desde la pantalla de órdenes
Con el ícono de check azul, el sistema abre el PDF de la nota fiscal para verlo o descargarlo.
- Si el PDF no abre, revisá si la orden tiene solo servicios: en el flujo actual, los servicios no generan nota de producto.
- Si el check azul no aparece, la orden todavía no se cerró. Todas las órdenes tienen que estar finalizadas para completar la facturación.
- Si aparece un ícono negro con una X, la numeración de la nota no volvió. Lo más común: la nota todavía no se facturó, faltó stock o quedó pendiente un paso administrativo interno. En ese caso, abrí un ticket en el canal de soporte y lo resolvemos con vos.
!img/pt/erp-ordens.jpg|Pantalla de órdenes de APPro ERP con los íconos de estado de la nota fiscal
# 4. Fotos en la cotización
Ahora se pueden adjuntar fotos dentro de la cotización, para uso interno: estado del vehículo, daños, piezas cambiadas o cualquier imagen para el historial.
- Entrá al menú Gestión de cotizaciones.
- Hacé clic derecho sobre la cotización.
- Elegí la última opción, con el ícono de cámara.
- Subí una imagen de la computadora o, desde una tablet o un celular, elegila de la galería o sacá la foto en el momento.
Las fotos quedan guardadas para que el equipo las consulte cuando haga falta.
!img/pt/orcamento-fotos.jpg|Foto adjunta a una cotización en APPro ERP""")

NOTA_PIRELLI = dict(slug="appro-erp-en-pirelli-conecta", title="APPro ERP en Pirelli Conecta", date="Abril 2026",
      img="img/notas/pirelli-conecta.jpg", ig=IG_APPRO_BR, link=("Pirelli Conecta ↗", "https://www.pirelliconecta.com.br"), body="""APPro ERP participó de Pirelli Conecta, en Brasil, con una palestra y un stand propio.
!img/notas/pirelli/equipo.jpg|El equipo de APPro ERP en Pirelli Conecta
# La palestra
Ricardo Drygala y Matias Borges presentaron los servicios de APPro ERP para los centros de servicio automotriz.
!img/notas/pirelli/palestra.jpg|Palestra de APPro ERP en Pirelli Conecta
!img/notas/pirelli/palestra-checklist.jpg|Presentación del checklist visual con inteligencia artificial
# El stand
En el stand, el equipo mostró los productos de APPro ERP a los visitantes del evento.
!img/notas/pirelli/stand-visitantes.jpg|Visitantes en el stand de APPro ERP
!img/notas/pirelli/stand.jpg|Stand de APPro ERP en Pirelli Conecta
Más información sobre Pirelli Conecta en pirelliconecta.com.br.""")

NOTA_SPIRIT = dict(slug="appro-erp-y-spiritshop", title="APPro ERP + SpiritShop: e-commerce integrado a tu negocio", date="Diciembre 2026",
      img="img/blog-pt/spiritshop.jpg", ig=IG_SPIRIT, solo_pt=True, link=("SpiritShop ↗", SPIRIT), body="""APPro ERP y SpiritShop se unen para que los centros de servicio vendan también por internet, con la gestión del negocio en APPro ERP.
# Qué es SpiritShop
SpiritShop es la plataforma de e-commerce especialista en el sector automotriz desde 2015: neumáticos, autopartes, motos y línea pesada, en Brasil, Argentina y Chile.
# Qué suma a tu centro de servicios
- Búsqueda por vehículo y por medida, con agendamiento de la instalación
- Pagos con Pix, tarjeta y boleto
- Envío con cotización en tiempo real
- Tienda para el consumidor final (B2C), para mayoristas (B2B) o las dos
- Apps para iOS y Android
# El video
Mirá cómo funciona APPro ERP con SpiritShop.""")

NOTA_LTE = dict(slug="appro-erp-en-latin-tyre-expo", title="APPro ERP en Latin Tyre & Auto Parts Expo 2026", date="Julio 2026",
      img="img/notas/latin-tyre-expo.jpg", ig=IG_LTE, link=("Latin Tyre Expo ↗", LTE), body="""En julio de 2026, APPro ERP participó con stand propio de Latin Tyre & Auto Parts Expo 2026, en el Panama Convention Center, en Panamá.
# La expo
Latin Tyre & Auto Parts Expo es la exposición más grande de autopartes, lubricantes y neumáticos de América Latina: reúne a más de 550 expositores internacionales y a compradores B2B de América Latina, Centroamérica y el Caribe.
# El stand
En el stand, el equipo mostró APPro ERP a centros de servicio, distribuidores y redes de la región.
# El video
Mirá cómo fue la participación de APPro ERP en la expo.""")

NOTA_EXPOBOR = dict(slug="appro-erp-en-expobor", title="APPro ERP en Expobor 2026", date="Agosto 2026",
      img="img/blog-pt/expobor.jpg", ig=IG_EXPOBOR_SIGA, li=LI_EXPOBOR, solo_pt=True, link=("Expobor ↗", EXPOBOR), body="""En agosto de 2026, APPro ERP estuvo presente en Expobor 2026, la feria de la industria del caucho en América Latina.
# La feria
Expobor es la mayor feria del sector: reúne innovaciones tecnológicas, máquinas, insumos y tendencias de toda la cadena productiva del caucho. La edición 2026 tuvo 9.500 visitantes, 200 marcas expositoras, 20.000 m² de exposición, 34 países y 20 horas de contenido.
# APPro ERP en Expobor
Allí mostramos APPro ERP a los visitantes de la feria.
# Los videos
Mirá la presencia de APPro ERP en Expobor junto a SIGA 2R, partner comercial no exclusivo de APPro ERP en Brasil, y la publicación de LinkedIn.""")

NOTA_ASOC = dict(slug="appro-erp-en-las-asociaciones-del-sector", title="APPro ERP, miembro de las asociaciones del sector del neumático", date="Diciembre 2026",
      img="img/notas/asociaciones.jpg", body="""APPro ERP participa activamente en las asociaciones que reúnen a los centros de servicio y distribuidores de neumáticos de la región. Hoy es miembro de UCON en Argentina, ANDELLAC en México y ASSOBAN en Brasil.
# UCON · Argentina
La Unión Comerciantes en Neumáticos de la República Argentina es una asociación nacional sin fines de lucro que integra la Federación Argentina del Neumático (FAN). Representa y defiende al sector del neumático ante organismos públicos y privados, y acompaña a sus socios con asesoramiento comercial, administrativo y jurídico.
# ANDELLAC · México
La Asociación Nacional de Distribuidores de Llantas y Plantas Renovadoras reúne al gremio llantero de México: capacitación técnica y administrativa, eventos, juntas regionales y alianzas comerciales para que los distribuidores crezcan.
# ASSOBAN · Brasil
La Asociación Brasileña de las Distribuidoras Bridgestone Bandag representa a sus asociados, impulsa la mejora continua de las empresas del sector y trabaja para que el recauchutado de neumáticos siga siendo una actividad sustentable y rentable.
# Por qué participamos
Estar cerca de las asociaciones nos permite conocer de primera mano los desafíos de los centros de servicio, compartir lo que aprendemos con más de 800 centros que operan con APPro ERP y sumar herramientas de gestión e inteligencia artificial a la agenda del sector.""")

NOTA_UCON = dict(slug="appro-erp-en-el-encuentro-nacional-del-neumatico", title="APPro ERP en el 1° Encuentro Nacional del Neumático", date="Octubre 2026",
      img="img/notas/encuentro-neumatico.jpg", ig=IG_UCON, link=("UCON ↗", "https://ucon.com.ar"), body="""Matías Borges, cofundador de APPro ERP, participó como expositor del 1° Encuentro Nacional del Neumático, organizado por FAN, UCON y ARAN en Villa Carlos Paz, Córdoba, en octubre de 2026.
# La charla
Su exposición abordó uno de los grandes desafíos de las empresas del sector: proteger la rentabilidad en una economía abierta y digitalizada.
- Gestión: cómo medir el negocio para tomar mejores decisiones.
- Estrategias comerciales para vender más servicios y fidelizar clientes.
- Herramientas que mejoran la toma de decisiones y fortalecen la competitividad.
# El encuentro
El Encuentro Nacional del Neumático reunió a comerciantes y centros de servicio de todo el país para compartir experiencias, generar vínculos y pensar los nuevos desafíos del sector. Desde FAN, UCON y ARAN agradecieron la participación de APPro ERP y su aporte a la comunidad.
# Por qué participamos
APPro ERP es miembro de UCON y participa activamente en las asociaciones del sector del neumático de Argentina, México y Brasil, compartiendo lo que aprendemos con más de 800 centros de servicio de la región.""")

POSTS = [NOTA_ASOC, NOTA_UCON, NOTA_SPIRIT, NOTA_BR, NOTA_EXPOBOR, NOTA_LTE, NOTA_PIRELLI] + POSTS1 + POSTS2 + POSTS3
cards = "".join(f'<a class="post-card{" solo-pt" if p.get("solo_pt") else ""}" href="blog-{p["slug"]}.html">{img(p["img"], p["title"])}<div><p class="rotulo">{p["date"]}</p><h3>{esc(p["title"])}</h3></div></a>' for p in POSTS)
P["blog.html"] = ("Blog", [
 hero("Blog · Novedades", '<span class="pre">Novedades de</span><em>APPro ERP</em>', "Nuevas funcionalidades, lanzamientos y casos para sacarle más provecho a tu centro de servicios.", solo=True),
 EVENTOS_BR.replace('"sec gris solo-pt"', '"sec solo-pt"').replace('</div></section>', ENCUENTRO_FINA + '</div></section>', 1),
 EVENTOS_ES,
 sec(f'<div class="grilla g3">{cards}</div>', "gris"),
], "Novedades y nuevas funcionalidades de APPro ERP.")
for p in POSTS:
    media = (yt(p["yt"], p["title"]) if p.get("yt") else "") + (ig_reel(p["ig"]) if p.get("ig") else "") + (li_post(p["li"]) if p.get("li") else "")
    extra = img(p["extra_img"], p["title"], "portada") if p.get("extra_img") else ""
    body = (f'<section class="sec"><div class="wrap"><article class="articulo"><p class="rotulo"><a href="blog.html" style="text-decoration:none">Blog</a> · {p["date"]}</p>'
            f'<h1 style="font-size:clamp(2.2rem,5vw,3.6rem)">{esc(p["title"])}</h1>{img(p["img"], p["title"], "portada")}{markup(p["body"])}{extra}{media}'
            f'<div class="botones" style="margin-top:28px">{btn("Solicitá una demo", DEMO)}{btn("Solicitar reunión", CAL, "linea")}{btn("Volver al blog", "blog.html", "linea")}{f'<a class="btn btn-linea" href="{p["link"][1]}" target="_blank" rel="noopener">{p["link"][0]}</a>' if p.get("link") else ""}</div></article></div></section>')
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
 sec(dos(titulo("Videos", 'Mirá las funcionalidades <em>del sistema</em>', "Podés ver algunos videos de las funcionalidades del sistema en nuestro canal de YouTube.") + botones(btn("Ingresar a APPro ERP", "login.html", "linea")), yt("wPipWvVlAp4", "APPro ERP")), "gris"),
], "Gracias por tu contacto.")

P["login.html"] = ("Ingresar a APPro ERP", [
 hero("Clientes", '<span class="pre">Ingresar a</span>APPro <em>ERP</em>', "Accedé a APPro ERP con tu usuario y contraseña.", btn("Ingresar a APPro ERP", SISTEMA), solo=True),
], "Ingresá a APPro ERP.")
