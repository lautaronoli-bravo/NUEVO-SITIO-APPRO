# Etapa 2: páginas por función de APPro ERP.
# Misma estructura en todas: portada con captura, antes / con APPro ERP, pasos, beneficios, preguntas frecuentes y demo.
# Textos y cifras: presentaciones comerciales de APPro ERP (Argentina y México, dic. 2026). Sin precios ni contabilidad.
from lib2 import *
from pages_a import _paso

P = {}


def _antes_despues(antes, con):
    return sec(titulo("Por qué cambiar", 'De la planilla <em>a un solo sistema</em>', centro=True)
               + grilla([card("Hoy", extra=checks(antes), cls="antes"), card("Con APPro ERP", extra=checks(con), cls="oscura")], "g2 fn-ad"), "gris")


def _pasos(t, h2, pasos):
    return sec(titulo(t, h2, centro=True) + '<ol class="pasos2">' + "".join(_paso(i + 1, *p) for i, p in enumerate(pasos)) + '</ol>')


def _beneficios(items, datos=()):
    d = grilla([stat(n, l) for n, l in datos], "g3") if datos else ""
    return sec(titulo("Beneficios", 'Lo que gana <em>tu negocio</em>', centro=True) + d + grilla([linea(a, b) for a, b in items], "g2"), "gris")


def _faq(items):
    return sec(titulo("Preguntas frecuentes", 'Lo que más <em>nos preguntan</em>', centro=True) + faq(items))


def _cierre(otras):
    enl = "".join(f'<a class="fn-otra" href="{h}">{t} →</a>' for h, t in otras)
    return sec('<div class="fn-cierre"><h2 class="display">Mirá cómo funciona <em>en tu taller</em></h2>'
               '<p>Te mostramos APPro ERP con un caso como el tuyo, en una demo de 30 minutos.</p>'
               + botones(btn("Solicitá una demo", DEMO), btn("Ver precios", "precios.html", "linea"))
               + f'<p class="fn-otras">Otras funciones: {enl}</p></div>')


def pagina(fn, titulo_pag, desc, hero_args, antes, con, pasos, beneficios, preguntas, otras, datos=()):
    rot, h1, bajada, imagen, alt = hero_args
    P[fn] = (titulo_pag, [
        hero(rot, h1, bajada, botones(btn("Solicitá una demo", DEMO), btn("Ver precios", "precios.html", "linea")), img(imagen, alt)),
        _antes_despues(antes, con),
        _pasos(*pasos),
        _beneficios(beneficios, datos),
        _faq(preguntas),
        _cierre(otras),
    ], desc)


FN = [("cotizaciones-y-ordenes.html", "Cotizaciones y órdenes"),
      ("facturacion-y-cuentas-corrientes.html", "Facturación y cuentas corrientes"),
      ("stock-e-inventario.html", "Stock e inventario"),
      ("turnos-recordatorios-y-reportes.html", "Turnos, recordatorios y reportes")]


def _otras(fn):
    return [x for x in FN if x[0] != fn]


# ---------- Cotizaciones y órdenes de servicio ----------
pagina("cotizaciones-y-ordenes.html", "Cotizaciones y órdenes de servicio",
       "Cotizaciones con opciones y formas de pago, enviadas por WhatsApp, y órdenes de servicio en un clic con APPro ERP.",
       ("Cotizaciones y órdenes", '<span class="pre">Presupuestos rápidos, claros y</span><em>súper profesionales</em>',
        "Del presupuesto a la venta: sabé qué se cotiza, qué se vende y por qué no se vende el resto.",
        "img/erp-precios-pago.jpg", "Precios de una opción de la cotización de APPro ERP según cada forma de pago"),
       ["Presupuestos armados a mano o en planillas", "Cada forma de pago se calcula aparte", "El presupuesto se pasa a la orden volviendo a cargar todo", "No sabés cuántos presupuestos terminan en venta"],
       ["Productos y servicios en un solo presupuesto, con todas sus formas de pago", "Tu cliente lo recibe por WhatsApp", "Del presupuesto a la orden de servicio en un clic", "Medís la conversión: presupuestado, vendido y % de venta"],
       ("Cómo funciona", 'Del presupuesto <em>a la venta</em>', [
           ("Presupuestar es simple", "Opciones, servicios y formas de pago", "Armá varias opciones en el mismo presupuesto, por ejemplo dos marcas de neumáticos, y sumá los servicios una sola vez. Tu cliente lo recibe por WhatsApp.", "img/tab-cotizaciones.jpg", "Cotización de APPro ERP con una opción, sus servicios y todas las formas de pago"),
           ("Orden de servicio en un clic", "Sin volver a cargar", "Del presupuesto a la orden de servicio, eligiendo qué opción trasladar. También la abrís desde el celular buscando la patente.", "img/app-nueva-orden.jpg", "Nueva orden de servicio en la app de APPro ERP"),
           ("Presupuestado vs. vendido", "Qué se vende y qué no", "Medimos cuántos presupuestos se transforman en venta y cuáles no. Sabé qué productos y servicios se venden para potenciarlos.", "img/erp-ordenes-zoom.jpg", "Gestión de órdenes en APPro ERP: cada pedido con su estado, servicios y total")]),
       [("Bloques de opciones", "Varias alternativas en la misma cotización, con sus servicios comunes."),
        ("Recargos y descuentos por forma de pago", "APPro ERP calcula el total de cada opción para cada forma de pago."),
        ("Cotización con stock en el mostrador", "Ves la disponibilidad mientras cotizás, sin llamar al depósito."),
        ("Tablero de órdenes", "Cada pedido en una tarjeta: vehículo, cliente, servicios, total y estado.")],
       [("¿El cliente puede elegir entre varias opciones?", "Sí. La cotización puede tener varias opciones, cada una con sus productos, servicios y el precio para cada forma de pago."),
        ("¿Cómo le llega la cotización al cliente?", "Por WhatsApp, con la opción, sus servicios y todas las formas de pago."),
        ("¿Tengo que volver a cargar todo para abrir la orden?", "No. Pasás del presupuesto a la orden de servicio en un clic, eligiendo qué opción trasladar."),
        ("¿Puedo ver qué presupuestos no se venden?", "Sí. APPro ERP mide la conversión: presupuestado, vendido y porcentaje de venta.")],
       _otras("cotizaciones-y-ordenes.html"),
       datos=[("+40%", "de cotizaciones post-check"), ("+30%", "de facturación con el checklist"), ("1 clic", "del presupuesto a la orden")])

# ---------- Facturación y cuentas corrientes ----------
pagina("facturacion-y-cuentas-corrientes.html", "Facturación y cuentas corrientes",
       "Facturación electrónica, cuentas corrientes, cobranzas, pagos a proveedores y tesorería en APPro ERP, conectados con la orden de servicio.",
       ("Ventas, cobranzas y cuenta corriente", '<span class="pre">De la orden a la</span><em>factura y la cobranza</em>',
        "Facturación electrónica, cuentas corrientes de clientes y proveedores, cobranzas y tesorería, conectadas con lo que pasa en el taller.",
        "img/erp-ordenes-zoom.jpg", "Gestión de órdenes en APPro ERP: de la orden de servicio a la facturación"),
       ["La orden y la factura se cargan dos veces", "Saldos de clientes en planillas que nadie actualiza", "Cobranzas sin agenda ni seguimiento", "Cajas y bancos que se concilian a mano"],
       ["La orden de servicio pasa a la factura sin volver a cargar", "Cuenta corriente con saldo, cuotas, vencimientos y antigüedad de deuda", "Cobranzas y recibos con agenda de cobranza", "Cajas, bancos y conciliación en el mismo sistema"],
       ("Cómo funciona", 'Del mostrador <em>a la caja</em>', [
           ("Facturá desde la orden", "Facturación electrónica", "Lo que se hizo en el taller llega a la factura sin volver a cargarlo, con la numeración y los datos fiscales de cada sucursal.", "img/erp-ordenes-zoom.jpg", "Órdenes en APPro ERP con su estado y total"),
           ("Cobrá y registrá", "Cobranzas y recibos", "Efectivo, transferencias y cheques, con retenciones, imputación parcial y agenda de cobranza.", "img/erp-precios-pago.jpg", "Formas de pago de una cotización de APPro ERP"),
           ("Pagá a proveedores", "Compras y tesorería", "Las facturas de proveedores se leen con IA desde una foto o PDF, y los pagos salen de cajas y bancos conciliados.", "img/tab-compras.jpg", "Carga de comprobantes de compra en APPro ERP")]),
       [("Cuenta corriente de clientes", "Extracto con saldo, cuotas y vencimientos, compensación y antigüedad de deuda."),
        ("Ficha única de cliente", "Condición fiscal, límite de crédito y plazo de pago en el mismo lugar."),
        ("Pedidos de venta y remitos", "Reserva de stock antes de facturar, entrega parcial y control de facturado contra entregado."),
        ("Auditable", "Nada se borra: las correcciones son anulaciones con su motivo.")],
       [("¿La factura sale de la orden de servicio?", "Sí. Lo que se cargó en la orden pasa a la factura sin volver a cargarlo."),
        ("¿Puedo registrar cobros parciales?", "Sí. Las cobranzas admiten imputación parcial, distintos medios de pago y retenciones."),
        ("¿Tiene agenda de cobranza?", "Sí. Ves qué vence, quién debe y desde cuándo, con la antigüedad de deuda de cada cliente."),
        ("¿Cómo se cargan las facturas de proveedores?", "Con una foto o un PDF: la IA lee la factura y propone la carga para que el equipo la revise y apruebe.")],
       _otras("facturacion-y-cuentas-corrientes.html"))

# ---------- Stock e inventario ----------
pagina("stock-e-inventario.html", "Stock e inventario",
       "Inventario valorizado por sucursal y depósito, listas de precios, compras con IA y transferencias entre locales en APPro ERP.",
       ("Compras, inventario y precios", '<span class="pre">Tu stock, a la vista en</span><em>cada sucursal y depósito</em>',
        "Inventario valorizado, listas de precios, compras y transferencias entre locales, conectados con la cotización y la factura.",
        "img/tab-compras.jpg", "Carga de comprobantes de compra en APPro ERP"),
       ["No sabés qué hay en cada local sin llamar", "Se vende lo que no hay y sobra lo que no se vende", "Precios en PDFs y planillas que se desactualizan", "Las facturas de proveedores se tipean a mano"],
       ["Existencia, reservado y disponible por sucursal y depósito", "La cotización y la factura descuentan del stock", "Listas de precios con vigencia, por cliente y por volumen", "Compras con lectura de facturas por foto o PDF"],
       ("Cómo funciona", 'De la compra <em>a la venta</em>', [
           ("Comprá con IA", "Órdenes de compra y facturas", "Solicitud, aprobación y recepción de la compra. La factura del proveedor se lee desde una foto o un PDF.", "img/tab-compras.jpg", "Carga de comprobantes de compra en APPro ERP"),
           ("Controlá el inventario", "Stock valorizado", "Existencia, reservado y disponible, con kardex y toma de inventario, por sucursal y depósito.", "img/app-productos.jpg", "Búsqueda de productos y servicios en la app de APPro ERP"),
           ("Mové la mercadería", "Transferencias y remitos", "Transferencias entre locales y depósitos, y recepción de proveedores con control de lo facturado contra lo entregado.", "img/erp-ordenes-zoom.jpg", "Órdenes en APPro ERP con su estado y total")]),
       [("Inventario por sucursal y depósito", "Cada local con su stock, y la casa central con la visión de toda la red."),
        ("Listas de precios", "Con vigencia, por cliente, con reglas por volumen y promoción, y consulta explicada."),
        ("Para mayoristas", "Cada cliente ve su lista y tu stock, y el pedido entra solo y descuenta de tu inventario."),
        ("Portal de proveedores", "Stock de varios proveedores, cotización de lo que no tenés y trazabilidad de cada pedido.")],
       [("¿Puedo ver el stock de todas las sucursales?", "Sí. La casa central ve stock, facturación y rentabilidad de todos los locales en una sola pantalla."),
        ("¿El stock se descuenta solo?", "Sí. Los pedidos de venta reservan stock antes de facturar, y la factura y el remito lo descuentan."),
        ("¿Puedo tener precios distintos por cliente?", "Sí. Las listas de precios pueden ser por cliente, con vigencia y reglas por volumen y promoción."),
        ("¿Cómo cargo las compras?", "Con una foto o un PDF de la factura del proveedor: la IA propone la carga y el equipo la revisa y aprueba.")],
       _otras("stock-e-inventario.html"))

# ---------- Turnos, recordatorios y reportes ----------
pagina("turnos-recordatorios-y-reportes.html", "Turnos, recordatorios y reportes",
       "Agenda de turnos, recordatorios automáticos por email y WhatsApp, y reportes gerenciales por sucursal en APPro ERP.",
       ("Turnos, recordatorios y reportes", '<span class="pre">Que cada cliente vuelva y</span><em>vos lo midas</em>',
        "Agenda del taller, recordatorios automáticos por email y WhatsApp, e indicadores online de retorno, recurrencia y checklist por sucursal.",
        "img/tab-fidelizacion.jpg", "Gestión de campañas en Marketing Platform BMP"),
       ["Turnos en un cuaderno o en el chat", "El cliente se olvida del próximo service", "Los recordatorios dependen de que alguien se acuerde", "Los reportes llegan tarde y cada uno tiene su versión"],
       ["Agenda del taller en el mismo sistema que la orden", "El próximo servicio queda programado por kilómetros o fecha", "Recordatorios automáticos por email y WhatsApp", "Indicadores online por sucursal y por empresa"],
       ("Cómo funciona", 'Del service <em>al próximo turno</em>', [
           ("Programá la próxima visita", "Desde el checklist", "Al cerrar el checklist, el próximo servicio queda programado por kilómetros o por fecha.", "img/app-checklist.jpg", "Checklist de APPro ERP en la app con el próximo servicio"),
           ("Recordá en automático", "Email y WhatsApp", "Recordatorios por email y por WhatsApp, con la API oficial de Meta, y campañas por servicio, vehículo y fecha de compra.", "img/tab-fidelizacion.jpg", "Gestión de campañas en Marketing Platform BMP"),
           ("Medí el retorno", "Reportes gerenciales", "Indicadores online de retorno, recurrencia y checklist, por sucursal y por empresa, con exportación a Excel.", "img/erp-ordenes-zoom.jpg", "Órdenes en APPro ERP con su estado y total")]),
       [("Recordatorios por producto", "Cada producto o servicio con su propio plazo de retorno."),
        ("WhatsApp API oficial de Meta", "Chat integrado y envíos masivos con plantillas aprobadas."),
        ("Encuestas NPS y recompensas", "Medís la experiencia y activás premios para el retorno."),
        ("Informes y tabla dinámica", "Ventas, deudores, antigüedad y una tabla dinámica con 21 dimensiones y 9 medidas.")],
       [("¿Los recordatorios salen solos?", "Sí. El próximo servicio queda programado y APPro ERP envía el recordatorio por email o WhatsApp cuando corresponde."),
        ("¿Qué WhatsApp usa?", "Podés usar la API oficial de Meta, con chat integrado y plantillas aprobadas, o la conexión por QR."),
        ("¿Puedo ver los indicadores de cada sucursal?", "Sí. Los reportes muestran retorno, recurrencia y checklist por sucursal y por empresa."),
        ("¿Puedo exportar los reportes?", "Sí. Los informes se exportan a Excel.")],
       _otras("turnos-recordatorios-y-reportes.html"),
       datos=[("48%", "de las visitas son recurrentes"), ("42%", "de la facturación: clientes con +1 compra"), ("+77%", "en ventas post-check")])
