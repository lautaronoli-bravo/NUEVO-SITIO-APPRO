# Guía: dominios del sitio (Lautaro en Vercel, Matías en el DNS)

El sitio nuevo de APPro ERP va a responder en **un solo dominio principal: `approerp.com`**. Los otros dos dominios redirigen a él de forma permanente (301), así Google no ve contenido duplicado y el posicionamiento se suma en un solo lugar.

| Dominio | Qué hace |
|---|---|
| `approerp.com` | **Principal.** Muestra el sitio (español; portugués en `/pt/`). |
| `www.approerp.com` | Redirige a `approerp.com`. |
| `approerp.com.br` y `www.approerp.com.br` | Redirigen al sitio en portugués: `approerp.com.br/precios.html` → `approerp.com/pt/precios.html`. Esta regla ya está en `vercel.json`. |
| `autopartespro.com` y `www.autopartespro.com` | Dominio histórico (hoy WordPress). Redirige a `approerp.com` con la misma ruta, y ahí las rutas viejas del WordPress llevan a las páginas nuevas (`vercel.json`). **No dar de baja nunca este dominio**: tiene años de posicionamiento y enlaces. |

El código ya está listo: el sitio usa `https://approerp.com` como dirección pública y la función de Meta acepta los tres dominios. Solo falta la configuración de Vercel y el DNS.

**Quién hace qué:** **Lautaro** configura Vercel (paso 2 y los puntos 1, 2 y 4 del paso 5). **Matías** maneja los dominios: cambia el DNS (pasos 1 y 3) y, si se verifica por DNS, carga los registros TXT de Meta y de Google (paso 5). Lautaro le pasa a Matías los valores que muestre Vercel para cada dominio.

**Importante, el orden:** primero `approerp.com` (pasos 2 y 3). Recién cuando abra bien, los otros dos. Si se cambian antes, redirigen a un dominio que todavía no responde.

---

## 1. Antes del cambio (Matías, un día antes si se puede)

1. **Backup del WordPress** de autopartespro.com (archivos y base de datos). No se borra; solo deja de recibir visitas.
2. **Captura de la zona DNS actual** de los tres dominios, para poder volver atrás.
3. **Correo: no tocar.** Los registros `MX`, `SPF` (TXT con `v=spf1`), `DKIM` y `DMARC` de autopartespro.com son del correo @autopartespro.com. Si se cambian, dejan de llegar los mails. Lo mismo si approerp.com tiene correo.
4. **Bajar el TTL** de los registros `@` y `www` a 300 segundos (5 minutos), así el cambio y una vuelta atrás se aplican rápido.

## 2. Vercel: agregar los dominios (Lautaro)

En el proyecto del sitio, **Settings › Domains**:

1. **`approerp.com`**: Add, y dejalo conectado a **Production**. Cuando Vercel pregunte por `www`, elegí que `www.approerp.com` **redirija a** `approerp.com`.
2. **`approerp.com.br`** y **`www.approerp.com.br`**: Add, conectados a **Production** (sin redirección en Vercel). La redirección a `/pt/` la hace `vercel.json`, que conserva la ruta.
3. **`autopartespro.com`** y **`www.autopartespro.com`** (ya están asociados): editá cada uno y elegí **Redirect to `approerp.com`**, con código **301 (permanente)**. Vercel conserva la ruta.
4. En **Settings › Git**, la rama de producción tiene que ser `main`.

Vercel muestra los registros DNS para cada dominio. **Pasale a Matías los valores que muestre Vercel**; normalmente son:

| Tipo  | Nombre | Valor |
|-------|--------|-------|
| A     | `@`    | `216.198.79.1` |
| CNAME | `www`  | `cname.vercel-dns.com` |

## 3. DNS, dominio por dominio (Matías)

En el panel de cada dominio (registrador o Cloudflare; `approerp.com.br` se administra en registro.br, en "Editar zona", si usa su DNS):

1. **Registro `A` de `@`**: el valor de Vercel (`216.198.79.1`). En autopartespro.com hoy apunta a `167.250.5.69` (el WordPress). Si hay otros `A` o un `AAAA` para `@`, borralos.
2. **`www`**: `CNAME` a `cname.vercel-dns.com`. Si hoy es un registro `A`, borralo y creá el `CNAME`.
3. **Si el DNS está en Cloudflare**: esos dos registros con la nube en **gris** ("DNS only"). Con la nube naranja, Vercel no emite el certificado.
4. No tocar `MX` ni TXT (correo, verificaciones de Google o Meta).

Orden: **approerp.com** → verificar (paso 4) → **approerp.com.br** → **autopartespro.com**.

### approerp.com en GoDaddy (revisado en dic. 2026)

Usa los servidores de nombres de GoDaddy (`ns69/ns70.domaincontrol.com`), así que los registros se cambian en GoDaddy, pestaña **DNS › Registros DNS**.

1. **Primero sacá el reenvío:** hoy approerp.com tiene un **reenvío (forwarding) a https://autopartespro.com** ("Redireccionamiento con máscara" o similar), en la pestaña **Reenvío**: en la fila de approerp.com, **Acciones › Eliminar**. Hay que eliminarlo antes de cargar los registros; si no, GoDaddy pisa el registro A con sus propias IPs de reenvío.
2. En **Registros DNS**: el registro `A` de `@` con valor `216.198.79.1` (borrá cualquier otro `A` de `@`, por ejemplo "Parked"), y `www` como `CNAME` a `cname.vercel-dns.com`.
3. Si approerp.com tiene registros `MX` o `TXT` (correo, verificaciones), no los toques.

### approerp.com.br: el DNS está en AWS (Route 53)

El dominio figura en GoDaddy, pero con **servidores de nombres personalizados de AWS** (`ns-…awsdns-…`). Los registros **no se cambian en GoDaddy**: se cargan en la zona alojada `approerp.com.br` de **Route 53**, en la cuenta de AWS del sistema (la misma de `crm`, `api` y las APIs).

1. **No cambies los servidores de nombres** en GoDaddy: primero mirá en Route 53 si esa zona tiene otros registros en uso (por ejemplo del sistema en Brasil).
2. En Route 53, zona `approerp.com.br`: registro `A` simple (no alias) para el dominio sin nombre, valor `216.198.79.1`, y un `CNAME` para `www` con valor `cname.vercel-dns.com`. TTL 300.
3. Lo hace **Juan**, que maneja la cuenta de AWS.

### autopartespro.com en Nuthost (zona revisada en dic. 2026)

Solo se cambian **tres** registros; todo lo demás queda igual:

| Registro | Hoy | Queda |
|---|---|---|
| `autopartespro.com.` A | `167.250.5.69` | `216.198.79.1` |
| `www.autopartespro.com.` CNAME | `autopartespro.com` | `cname.vercel-dns.com` |
| `mail.autopartespro.com.` CNAME | `autopartespro.com` | **A `167.250.5.69`** (borrar el CNAME y crear un A) |

- **`mail`**: hoy apunta al dominio principal; si no se cambia, después del cambio quedaría apuntando a Vercel y dejaría de funcionar lo que use `mail.autopartespro.com` en el hosting (webmail o SMTP de cPanel). Con el registro A sigue yendo al hosting de siempre.
- **No tocar**: los MX de Google (el correo es Google Workspace), los TXT (SPF, DKIM de Mandrill, Amazon SES y cPanel, DMARC, verificaciones de Google y Microsoft) ni los subdominios del sistema y las APIs (`crm`, `test`, `api`, `apis`, `apisdev`, `apisnet`, `apisnetdev`, `apisnetprod`, `apisnettest`), ni `market`, `news`, `autodiscover`, `ftp`, `cpanel`, `webmail`, `webdisk`, `whm`, `p1`, `cpcalendars`, `cpcontacts`.
- **TTL**: hoy el A está en 14400 (4 horas). Bajalo a 300 al menos 4 horas antes del cambio.
- El SPF ya incluye la IP del hosting (`ip4:167.250.5.69`), así que el correo que sale del hosting sigue autorizado después del cambio.
- **Antes de dar de baja el hosting** de Nuthost: ahí viven también `mail`, `ftp`, `cpanel`, `webmail` y `p1`, y la IP está en el SPF. Revisá que nada los use antes de cancelarlo.

## 4. Verificar (los dos)

En **Settings › Domains**, cada dominio tiene que quedar en **Valid Configuration**; el certificado SSL lo emite Vercel solo. Después, en una ventana de incógnito y en el celular con datos móviles:

| Abrí | Tiene que pasar |
|---|---|
| `https://approerp.com` | Abre el sitio nuevo. |
| `https://www.approerp.com` | Redirige a `https://approerp.com`. |
| `https://approerp.com/api/pais` | Responde el país, por ejemplo `{"pais":"AR"}`. |
| `https://approerp.com.br` | Lleva a `https://approerp.com/pt/`. |
| `https://approerp.com.br/precios.html` | Lleva a `https://approerp.com/pt/precios.html`. |
| `https://autopartespro.com` | Lleva a `https://approerp.com`. |
| `https://autopartespro.com/precios.html` | Lleva a `https://approerp.com/precios.html`. |
| `https://autopartespro.com/precios-argentina` | Termina en Precios (rutas viejas del WordPress). |

Y mandá un mail a una casilla @autopartespro.com para confirmar que el correo sigue llegando.

**Si algo falla:** cargá de nuevo los valores de la captura del paso 1.2 (en autopartespro.com, el `A` de `@` vuelve a `167.250.5.69`). Con el TTL en 5 minutos, vuelve rápido.

## 5. Después del cambio (Lautaro, salvo los registros TXT, que carga Matías)

1. **Token de Meta:** en Vercel, **Settings › Environment Variables**, cargá `META_CAPI_TOKEN` (se genera en el Administrador de eventos de Meta, en el Pixel, Conversions API) y hacé un redeploy. Sin el token, el Pixel funciona igual, solo desde el navegador.
2. **Verificación de dominio en Meta:** en el Business Manager (Configuración del negocio › Seguridad de la marca › Dominios), agregá `approerp.com` y verificalo por registro TXT en el DNS, o pasale la etiqueta `<meta name="facebook-domain-verification" …>` a quien mantiene el sitio para que la agregue.
3. **Google Search Console:** agregá la propiedad de dominio `approerp.com` (se verifica con un TXT en el DNS). Después, en la propiedad de `autopartespro.com`, usá **Configuración › Cambio de dirección** hacia `approerp.com`. Durante unas semanas el posicionamiento puede moverse un poco; con las redirecciones 301 se recupera.
4. **Hotjar y Yandex Metrica:** en cada panel, cambiá la dirección del sitio a `https://approerp.com` para que los informes queden bien filtrados.
5. **Vista previa en redes:** en https://developers.facebook.com/tools/debug/ pegá `https://approerp.com` y `https://approerp.com/pt/index.html` y tocá **Volver a extraer**.
6. **TTL:** si todo anda bien un par de días, subilo a 3600.
7. **WordPress:** el hosting se puede dar de baja cuando se confirme que no hace falta (conservá el backup). El **dominio** autopartespro.com se mantiene siempre, apuntando a Vercel.
