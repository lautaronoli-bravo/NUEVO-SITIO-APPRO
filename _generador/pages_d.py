# ===================== PÁGINAS POR TIPO DE NEGOCIO (GEO-05) =====================
# Solo afirman funciones que ya aparecen en el sitio. Borrador: revisar con comercial antes de publicar.
from lib2 import hero, sec, titulo, btn, botones, checks, faq, DEMO
P = {}

def _tipo(h1_pre, h1_em, bajada, items, preguntas, rot):
    return [
        hero(rot, f'<span class="pre">{h1_pre}</span>{h1_em}', bajada,
             btn("Solicitá una demo gratis", DEMO) + btn("Ver precios", "precios.html", "linea"), solo=True),
        sec(titulo("Qué incluye", "Lo que necesita tu negocio, <em>en un solo sistema</em>") + checks(items), "gris"),
        sec(titulo("Preguntas frecuentes", "Dudas <em>comunes</em>") + faq(preguntas)),
        sec(titulo("Empezá hoy", "Vemos tu caso <em>en una demo</em>", "Te mostramos APPro ERP con la operación de tu negocio y te contamos qué plan conviene.", centro=True)
            + botones(btn("Solicitá una demo gratis", DEMO), btn("Ver precios", "precios.html", "linea")), "azul"),
    ]

P["software-para-talleres-mecanicos.html"] = ("Software para talleres mecánicos", _tipo(
    "Software para talleres mecánicos", "<em>que ordena cada orden de servicio</em>",
    "APPro ERP reúne recepción, checklist, cotizaciones, turnos y seguimiento de clientes en un solo sistema, pensado para el día a día del taller.",
    ["Recepción y orden de servicio con los datos del vehículo", "Checklist digital de inspección con firma de conformidad",
     "Cotizaciones y seguimiento de oportunidades de venta", "Recordatorios por WhatsApp y email para volver a traer al cliente"],
    [("¿Sirve para un taller chico?", "Sí. Hay planes para cada etapa de crecimiento: en Argentina, APPro ERP Digital+, Smart, Vision y Corporativo; en México y Brasil, Digital, Smart y Vision. Los precios por país están en la página de precios."),
     ("¿Qué pasa después de la demo?", "Un asesor te acompaña en la implementación y en el uso del sistema, con soporte para tu equipo.")],
    "Talleres mecánicos"))

P["software-para-lubricentros.html"] = ("Software para lubricentros", _tipo(
    "Software para lubricentros", "<em>para cada cambio de aceite</em>",
    "Órdenes de servicio rápidas, recordatorios del próximo cambio y control de stock desde un solo sistema.",
    ["Órdenes de servicio con checklist digital de inspección", "Recordatorios personalizables por producto",
     "Visualización y descuento de stock precargado", "Cotizaciones con precios por forma de pago"],
    [("¿Sirve si tengo más de una sucursal?", "APPro ERP incorpora gestión de stock por sucursal. Consultá la demo para ver cómo se configura en tu caso."),
     ("¿Cómo empiezo?", "Pedí una demo gratis. Te mostramos el sistema con tu operación y te explicamos el plan que conviene.")],
    "Lubricentros"))

P["software-para-gomerias.html"] = ("Software para gomerías", _tipo(
    "Software para gomerías", "<em>con escaneo de neumáticos</em>",
    "ScanPro escanea patente y neumáticos con el celular, y APPro ERP organiza cotizaciones, órdenes y recordatorios de tu gomería.",
    ["ScanPro: escaneo de neumáticos con el celular y diagnóstico del desgaste", "Aviso al cliente sobre el estado de sus neumáticos",
     "Cotizaciones con precios por forma de pago", "Stock precargado con descuento automático"],
    [("¿Qué hace ScanPro?", "Escanea la patente y los neumáticos con el celular, diagnostica el desgaste y permite avisarle al cliente."),
     ("¿Necesito equipos especiales?", "ScanPro funciona desde el celular. Te contamos los requisitos en la demo.")],
    "Gomerías"))

P["software-para-concesionarias.html"] = ("Software para concesionarias", _tipo(
    "Software para concesionarias", "<em>con posventa integrada</em>",
    "Historial de vehículos, órdenes de servicio y campañas de fidelización para la posventa de tu concesionaria.",
    ["Historial de vehículos y órdenes de servicio", "Cotizaciones y seguimiento de la posventa",
     "Campañas de marketing con BMP", "Integración con APPro ERP para la administración"],
    [("¿Se puede integrar con un ERP?", "Sí. APPro ERP conecta la operación del taller con la administración, en un solo sistema."),
     ("¿Qué incluye la posventa?", "Órdenes de servicio, cotizaciones, recordatorios a clientes y reportes. Te mostramos el alcance en la demo.")],
    "Concesionarias"))

P["software-para-redes-de-servicio.html"] = ("Software para redes de centros de servicio", _tipo(
    "Software para redes de centros de servicio", "<em>con control centralizado</em>",
    "Reportes gerenciales, stock por sucursal e integración por API para administrar varios centros de servicio.",
    ["Reportes gerenciales para dirección", "Gestión de stock por sucursal",
     "API de integración con sistemas externos", "Tableros con Power BI para seguir los resultados"],
    [("¿Se puede integrar con otros sistemas?", "Sí. APPro ERP ofrece API de integración para conectar sistemas externos."),
     ("¿Sirve para una red con varias sucursales?", "Sí. Te mostramos en la demo cómo se organiza la operación de cada centro de servicio.")],
    "Redes de servicio"))

# Enlaces a las páginas por tipo de negocio, usados en Soluciones.
LINKS = [("Talleres mecánicos", "software-para-talleres-mecanicos.html"), ("Lubricentros", "software-para-lubricentros.html"),
         ("Gomerías", "software-para-gomerias.html"), ("Concesionarias", "software-para-concesionarias.html"),
         ("Redes de servicio", "software-para-redes-de-servicio.html")]
