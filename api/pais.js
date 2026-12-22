// Devuelve solo el país del visitante (código ISO de 2 letras) a partir del
// encabezado que agrega Vercel. No registra ni guarda nada.
module.exports = function handler(req, res) {
  const pais = String(req.headers["x-vercel-ip-country"] || "").toUpperCase();
  res.setHeader("Cache-Control", "private, no-store");
  res.status(200).json({ pais: /^[A-Z]{2}$/.test(pais) ? pais : null });
};
