// Conversions API de Meta: reenvía al servidor de Meta los eventos del Pixel.
// Runtime: Vercel Functions, Node.js 20 (fetch nativo, sin dependencias).
//
// Qué recibe Meta: nombre del evento, event_id (para deduplicar con el Pixel del
// navegador), URL de la página, fecha y hora, IP y navegador del visitante, y las
// cookies de Meta _fbp / _fbc si existen. NO se envían nombre, email ni teléfono.
// El navegador solo llama a esta función si el visitante aceptó "Marketing".
//
// Variables de entorno (panel de Vercel → Settings → Environment Variables):
//   META_CAPI_TOKEN        obligatorio, token de acceso de la Conversions API (secreto)
//   META_PIXEL_ID          opcional, por defecto el Pixel del sitio
//   META_TEST_EVENT_CODE   opcional, para ver los eventos en "Probar eventos"
//   META_GRAPH_VERSION     opcional, versión de la Graph API (por defecto abajo)

const PIXEL_POR_DEFECTO = "1760549641174044";
const GRAPH_POR_DEFECTO = "v24.0";
const EVENTOS = new Set(["PageView", "Contact", "Lead"]);
const ORIGENES = [/^https:\/\/(www\.)?approerp\.com(\.br)?$/, /^https:\/\/(www\.)?autopartespro\.com$/, /^https:\/\/[a-z0-9-]+\.vercel\.app$/];

function origenValido(origen) {
  return typeof origen === "string" && ORIGENES.some((re) => re.test(origen));
}

function texto(v, max) {
  return typeof v === "string" && v.length > 0 && v.length <= max ? v : undefined;
}

module.exports = async function handler(req, res) {
  const origen = req.headers.origin;
  if (origenValido(origen)) {
    res.setHeader("Access-Control-Allow-Origin", origen);
    res.setHeader("Vary", "Origin");
  }
  if (req.method === "OPTIONS") {
    res.setHeader("Access-Control-Allow-Methods", "POST");
    res.setHeader("Access-Control-Allow-Headers", "Content-Type");
    return res.status(204).end();
  }
  if (req.method !== "POST") return res.status(405).json({ ok: false });
  if (!origenValido(origen)) return res.status(403).json({ ok: false });

  const token = process.env.META_CAPI_TOKEN;
  if (!token) return res.status(503).json({ ok: false, motivo: "sin_configurar" });

  let cuerpo = req.body;
  if (typeof cuerpo === "string") {
    try { cuerpo = JSON.parse(cuerpo); } catch { return res.status(400).json({ ok: false }); }
  }
  cuerpo = cuerpo || {};

  const nombre = cuerpo.event_name;
  const eventId = texto(cuerpo.event_id, 64);
  const url = texto(cuerpo.event_source_url, 500);
  if (!EVENTOS.has(nombre) || !eventId || !url) return res.status(400).json({ ok: false });
  let urlHost;
  try { urlHost = new URL(url).origin; } catch { return res.status(400).json({ ok: false }); }
  if (!origenValido(urlHost)) return res.status(400).json({ ok: false });

  const ip = String(req.headers["x-forwarded-for"] || "").split(",")[0].trim() || undefined;
  const userData = {
    client_ip_address: ip,
    client_user_agent: texto(req.headers["user-agent"], 500),
    fbp: texto(cuerpo.fbp, 200),
    fbc: texto(cuerpo.fbc, 300),
  };

  const evento = {
    event_name: nombre,
    event_time: Math.floor(Date.now() / 1000),
    event_id: eventId,
    event_source_url: url,
    action_source: "website",
    user_data: userData,
  };

  const pixel = process.env.META_PIXEL_ID || PIXEL_POR_DEFECTO;
  const version = process.env.META_GRAPH_VERSION || GRAPH_POR_DEFECTO;
  const datos = { data: [evento] };
  datos.access_token = token; // en el cuerpo, no en la URL: no queda en registros de URLs
  if (process.env.META_TEST_EVENT_CODE) datos.test_event_code = process.env.META_TEST_EVENT_CODE;

  try {
    const r = await fetch(`https://graph.facebook.com/${version}/${pixel}/events`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(datos),
    });
    // No se registra el cuerpo del evento ni la respuesta: solo el resultado.
    if (!r.ok) {
      console.error("meta-evento: Meta respondió", r.status);
      return res.status(502).json({ ok: false });
    }
    return res.status(200).json({ ok: true });
  } catch (e) {
    console.error("meta-evento: sin conexión con Meta");
    return res.status(502).json({ ok: false });
  }
};
