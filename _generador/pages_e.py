from lib2 import *

P = {}

# ===================== BRAVO BOXES =====================
def _bb_mod(num, rot, titulo_, texto, tag):
    return (f'<div class="card bb-mod"><span class="bb-num">{num}</span><p class="rotulo">{rot}</p>'
            f'<h3>{titulo_}</h3><p>{texto}</p><span class="bb-tag">{tag}</span></div>')

def _bb_plan(nombre, claim, precio, sub, texto, rec=False):
    return (f'<div class="card bb-plan{" bb-rec" if rec else ""}">'
            + ('<span class="erp-tag">Más elegido</span>' if rec else '')
            + f'<p class="rotulo">{nombre}</p><h3>{claim}</h3>'
            + f'<p class="bb-precio">{precio}</p><p class="bb-sub">{sub}</p><p>{texto}</p></div>')

FLUJO = ('<div class="bb-flujo">'
         '<div class="bb-nodo"><small>Tu sistema de gestión</small><b>APPro ERP</b><span>o el sistema que uses hoy</span>'
         '<em>Seguís cargando ventas, cotizaciones y stock como siempre.</em></div>'
         '<div class="bb-puente" aria-hidden="true"><span class="bb-pulso"></span><span class="bb-pulso p2"></span>'
         '<p>Se conecta y lee tus datos</p><p class="bb-sub">Sin doble carga</p></div>'
         '<div class="bb-nodo bb-nodo-b"><small>Producto aparte · se contrata por separado</small><b>BraVo Boxes</b>'
         '<span>Gestión · PricePro · Mercado</span></div></div>')

CHAT = ('<div class="bb-chat" aria-hidden="true">'
        '<div class="bb-burbuja bb-yo">¿Cómo viene mi ticket promedio este mes?</div>'
        '<div class="bb-burbuja bb-sophia"><small>SophIA</small>Te respondo con tus propios números, por sucursal, y te muestro cada cálculo.</div>'
        '</div>')

P["bravo-boxes.html"] = ("BraVo Boxes", [
 hero("Producto aparte de APPro", '<span class="pre">BraVo Boxes:</span>tus datos, <em>convertidos en decisiones</em>',
      "Se conecta a tu sistema de gestión y lee tus datos para mostrarte cómo está tu negocio, a qué precio vender y qué pasa en el mercado. Sin doble carga.",
      btn("Solicitá una demo", DEMO) + btn("Ver planes", "#planes", "linea")),
 sec(FLUJO, "chica bb-sec-flujo"),
 sec(titulo("Los tres módulos", 'Tres miradas sobre <em>tu negocio</em>', "Cada módulo trabaja con tus datos y te deja la decisión en la mano.", centro=True)
     + grilla([_bb_mod("01", "Gestión", "Cómo está tu negocio", "Ventas, ticket, cotizaciones y checklist, por sucursal.", "Tu propio tablero"),
               _bb_mod("02", "PricePro", "A qué precio vender", "Tu precio contra la competencia, producto por producto.", "Recomendación explicada"),
               _bb_mod("03", "Mercado", "Qué pasa afuera", "La escalera de competidores, para que sepas dónde estás parado.", "Se actualiza cada noche")], "g3")),
 sec(dos(titulo("SophIA", 'SophIA lee los tres módulos y <em>te responde con tus números</em>', "Preguntale en lenguaje natural y recibí respuestas con tus propios datos.")
         + checks(["Cada número, explicado", "Tus datos son tuyos", "Trabaja mientras dormís"]),
         CHAT), "gris"),
 sec(titulo("Planes", 'Empezá gratis, <em>crecé con Bravo</em>', "Planes para clientes de APPro. Precios en dólares (USD) por mes.", centro=True)
     + grilla([_bb_plan("Standard", "Empezá gratis", "Gratis", "para clientes de APPro", "Gestión y Mercado con los datos que ya cargás en APPro. PricePro en las 5 medidas de Bravo y 1 sitio de tu competencia."),
               _bb_plan("Plus", "Más medidas y tu IA", "USD 150", "por mes", "20 medidas, 10 sitios de tu competencia y la conexión con tus propias IA (API y MCP).", rec=True),
               _bb_plan("Copiloto", "Bravo a tu lado", "USD 350", "por mes · incluido en VISION", "Todo Plus, con un consultor de Bravo: 1 reunión por mes, seguimiento y hasta 8 h de personalización."),
               _bb_plan("Corporate", "Tu empresa digital", "A cotizar", "desarrollo y Copiloto", "Plataforma de digitalización integral a medida: fichaje, órdenes, alertas y procesos con IA.")])
     + '<p class="bb-nota">BraVo Boxes se contrata por separado y se conecta a tu sistema. Precios por empresa, más IVA, hasta 3 sucursales. Pago anual: pagás 10 meses y usás 12. SophIA se usa con créditos aparte (USD 5 de regalo al empezar).</p>', "gris", id_="planes"),
 sec(titulo("Para quién", 'Elegí el plan según <em>tu negocio</em>', centro=True)
     + grilla([linea("Taller o gomería de una sucursal", "Standard · gratis con APPro"),
               linea("Cadenas de retail", "Plus o Copiloto · +USD 25 por sucursal"),
               linea("Mayoristas y distribuidores", "Corporate · a cotizar")], "g3")),
 sec(titulo("Próximo paso", 'Mirá BraVo Boxes <em>con tus propios datos</em>', "Agendemos una demostración y vemos qué te muestra tu negocio.", centro=True)
     + botones(btn("Solicitá una demo", DEMO), btn("Consultá por WhatsApp", WA, "linea")), "gris"),
], "BraVo Boxes: se conecta a tu sistema, lee tus datos y te muestra cómo está tu negocio, a qué precio vender y qué pasa en el mercado.")
