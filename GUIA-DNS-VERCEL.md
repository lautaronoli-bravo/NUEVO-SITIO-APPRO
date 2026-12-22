# Guía: pasar autopartespro.com a Vercel

Hoy autopartespro.com muestra el WordPress. Con estos pasos pasa a mostrar el sitio nuevo, que ya está publicado en Vercel. Lleva unos 30 minutos de trabajo y después hay que esperar a que el cambio se propague (de minutos a unas horas).

**Qué se necesita**
- Acceso al proyecto del sitio en Vercel.
- Acceso al panel donde se administra el DNS de autopartespro.com (el registrador del dominio o Cloudflare, según dónde esté hoy).

---

## 1. Antes del cambio (un día antes, si se puede)

1. **Backup del WordPress.** Exportá el sitio completo (archivos y base de datos) desde el hosting o con un plugin de backup. El WordPress no se borra; solo deja de recibir las visitas.
2. **Anotá los registros DNS actuales.** Sacá una captura de toda la zona DNS del dominio. Si algo sale mal, con eso se vuelve atrás.
3. **Identificá los registros del correo y no los toques.** Los registros `MX`, `SPF` (TXT con `v=spf1`), `DKIM` y `DMARC` son del correo. Si se borran o se cambian, dejan de llegar los mails de @autopartespro.com.
4. **Bajá el TTL** de los registros `@` y `www` a 300 segundos (5 minutos). Así el cambio y una eventual vuelta atrás se aplican rápido. Hacelo con un día de anticipación para que el TTL viejo venza.

## 2. Agregar el dominio en Vercel

1. En Vercel, entrá al proyecto del sitio, después a **Settings** y a **Domains**.
2. Tocá **Add** y escribí `autopartespro.com`. Elegí la opción recomendada: `www.autopartespro.com` redirige a `autopartespro.com` (o al revés; lo importante es que uno redirija al otro).
3. Vercel muestra los registros DNS que hay que cargar para **tu** proyecto. **Usá exactamente los valores que muestra Vercel.** Suelen ser de este tipo:

| Tipo  | Nombre | Valor (ejemplo; usá el que te dé Vercel) |
|-------|--------|------------------------------------------|
| A     | `@`    | `76.76.21.21`                            |
| CNAME | `www`  | `cname.vercel-dns.com`                   |

4. Revisá en **Settings, Git** que la rama de producción sea `main`. Ahí se publica cada cambio del sitio.

## 3. Cambiar el DNS

En el panel del DNS de autopartespro.com:

1. **Registro `A` de `@`** (el dominio sin www): cambiá el valor por el que mostró Vercel. Si hay más de un registro `A` o un `AAAA` para `@`, borralos: si quedan, parte de las visitas sigue yendo al WordPress.
2. **Registro de `www`:** dejalo como `CNAME` al valor de Vercel. Si hoy es un registro `A`, borralo y creá el `CNAME`.
3. **Si el DNS está en Cloudflare:** dejá esos dos registros con la nube en **gris** ("DNS only"). Con la nube naranja, Vercel no puede emitir el certificado SSL.
4. No toques los registros `MX` ni los TXT del correo, ni los de verificación de Google o Meta.

## 4. Verificar

1. Volvé a **Settings, Domains** en Vercel. En unos minutos los dos dominios tienen que quedar con el tilde de **Valid Configuration**. Vercel emite solo el certificado SSL (el candado).
2. Abrí estas direcciones en una ventana de incógnito y en el celular con datos móviles (no el wifi de la oficina):
   - `https://autopartespro.com`: tiene que abrir el sitio nuevo.
   - `https://www.autopartespro.com`: tiene que redirigir al anterior.
   - `https://autopartespro.com/precios-argentina`: tiene que llevar a Precios (prueba de las redirecciones del WordPress).
   - `https://autopartespro.com/pt/index.html`: el sitio en portugués.
   - `https://autopartespro.com/api/pais`: tiene que responder con el código del país (por ejemplo `{"pais":"AR"}`).
3. Mandá un mail a una casilla @autopartespro.com y confirmá que llega.

Si algo falla y hay que volver atrás: cargá de nuevo los valores de la captura del paso 1.2. Con el TTL en 5 minutos, vuelve rápido.

## 5. Después del cambio

1. **Avisale a Claude** (o a quien mantenga el generador) para cambiar `SITE_URL` en `_generador/lib2.py` a `https://autopartespro.com` y volver a publicar. Así la vista previa al compartir links apunta al dominio propio.
2. **Token de Meta:** en Vercel, **Settings, Environment Variables**, cargá `META_CAPI_TOKEN` (lo genera el Business Manager de Meta, en la configuración del Pixel, Conversions API). Después hacé un redeploy. Sin el token, el Pixel funciona igual, solo desde el navegador.
3. **Google Search Console:** si la propiedad de autopartespro.com ya está verificada por DNS, sigue funcionando. Pedí que se vuelva a rastrear la página de inicio.
4. **Vista previa en redes:** en el depurador de Facebook (https://developers.facebook.com/tools/debug/) pegá `https://autopartespro.com` y `https://autopartespro.com/pt/index.html` y tocá **Volver a extraer**, para que WhatsApp y Facebook muestren la tarjeta nueva.
5. Dejá el TTL en 300 un par de días. Si todo anda bien, subilo a 3600.
6. El hosting del WordPress se puede dar de baja cuando confirmes que no lo necesitás (conservá el backup).
