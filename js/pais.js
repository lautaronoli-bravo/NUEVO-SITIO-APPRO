/* Versión por país (Argentina, México, Brasil, otros países de LATAM).
   - Detección: función propia de Vercel /api/pais (solo devuelve el código de país);
     si no existe (GitHub Pages) o falla, zona horaria e idioma del navegador.
   - Se guarda solo el código en localStorage ("appro-pais"); nada personal ni servicios externos.
   - Precios abre en la pestaña del país; Brasil abre en portugués la primera visita;
     los testimonios del país van primero; el selector del pie permite cambiarlo. */
(function () {
  var CLAVE = 'appro-pais', IDIOMA = 'appro-idioma';
  var VALIDOS = { ar: 1, mx: 1, br: 1, latam: 1 };
  var esPT = /\/pt\//.test(location.pathname);

  function leer() { try { return JSON.parse(localStorage.getItem(CLAVE) || 'null'); } catch (e) { return null; } }
  function guardar(pais, fuente, iso) { try { localStorage.setItem(CLAVE, JSON.stringify(iso ? { pais: pais, fuente: fuente, iso: iso } : { pais: pais, fuente: fuente })); } catch (e) {} }

  function grupo(iso) {
    iso = (iso || '').toUpperCase();
    if (iso === 'AR') return 'ar';
    if (iso === 'MX') return 'mx';
    if (iso === 'BR') return 'br';
    return iso ? 'latam' : null;
  }

  function porNavegador() {
    var tz = ''; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    var len = (navigator.language || '').toLowerCase();
    if (/^America\/Argentina\//.test(tz) || /^es-ar/.test(len)) return 'ar';
    if (/^America\/(Mexico_City|Cancun|Merida|Monterrey|Matamoros|Chihuahua|Ciudad_Juarez|Ojinaga|Mazatlan|Bahia_Banderas|Hermosillo|Tijuana)$/.test(tz) || /^es-mx/.test(len)) return 'mx';
    if (/^America\/(Sao_Paulo|Bahia|Fortaleza|Recife|Belem|Maceio|Araguaina|Manaus|Cuiaba|Campo_Grande|Porto_Velho|Boa_Vista|Rio_Branco|Santarem|Noronha|Eirunepe)$/.test(tz) || /^pt-br/.test(len)) return 'br';
    return 'latam';
  }

  function detectar(listo) {
    var g = leer();
    if (g && VALIDOS[g.pais]) return listo(g.pais, false);
    var hecho = false;
    function fin(p, fuente, iso) { if (hecho) return; hecho = true; guardar(p, fuente, iso); listo(p, true); }
    var raiz = esPT ? '../' : '';
    if (window.fetch && /(^|\.)(autopartespro\.com|approerp\.com(\.br)?)$|\.vercel\.app$/.test(location.hostname)) {
      var t = setTimeout(function () { fin(porNavegador(), 'navegador'); }, 1500);
      fetch('/api/pais').then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
        clearTimeout(t); var iso = d && /^[A-Z]{2}$/.test(d.pais || '') ? d.pais : null; fin(grupo(iso) || porNavegador(), 'auto', iso);
      }).catch(function () { clearTimeout(t); fin(porNavegador(), 'navegador'); });
    } else { fin(porNavegador(), 'navegador'); }
  }

  /* Inicio: rótulo con bandera y país arriba del título (solo en la home, que tiene .hero-foto).
     Argentina, México y Brasil con bandera dibujada; el resto de Latinoamérica con el nombre del país
     detectado por Vercel y su bandera emoji (si el sistema no dibuja banderas emoji, un globo).
     Sin país detectado o fuera de Latinoamérica: "Latinoamérica". */
  var LATAM = { BO: ['Bolivia', 'Bolívia', 'da'], CL: ['Chile', 'Chile', 'do'], CO: ['Colombia', 'Colômbia', 'da'], CR: ['Costa Rica', 'Costa Rica', 'da'],
    CU: ['Cuba', 'Cuba', 'de'], DO: ['República Dominicana', 'República Dominicana', 'da'], EC: ['Ecuador', 'Equador', 'do'], SV: ['El Salvador', 'El Salvador', 'de'],
    GT: ['Guatemala', 'Guatemala', 'da'], HN: ['Honduras', 'Honduras', 'de'], NI: ['Nicaragua', 'Nicarágua', 'da'], PA: ['Panamá', 'Panamá', 'do'],
    PY: ['Paraguay', 'Paraguai', 'do'], PE: ['Perú', 'Peru', 'do'], PR: ['Puerto Rico', 'Porto Rico', 'de'], UY: ['Uruguay', 'Uruguai', 'do'], VE: ['Venezuela', 'Venezuela', 'da'] };
  var BANDERA = {
    ar: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#74ACDF"/><rect y="6.67" width="30" height="6.67" fill="#fff"/><circle cx="15" cy="10" r="2.2" fill="#F6B40E"/></svg>',
    mx: '<svg viewBox="0 0 30 20"><rect width="10" height="20" fill="#006847"/><rect x="10" width="10" height="20" fill="#fff"/><rect x="20" width="10" height="20" fill="#CE1126"/><circle cx="15" cy="10" r="2.4" fill="#8C6239"/></svg>',
    br: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#009C3B"/><path d="M15 2.5 27 10 15 17.5 3 10Z" fill="#FFDF00"/><circle cx="15" cy="10" r="4.2" fill="#002776"/></svg>',
    globo: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5c2.8 3 2.8 16 0 19M12 2.5c-2.8 3-2.8 16 0 19"/></svg>' };
  function emojiBandera(iso) {
    var e = String.fromCodePoint(0x1F1E6 + iso.charCodeAt(0) - 65, 0x1F1E6 + iso.charCodeAt(1) - 65);
    try { /* ¿el sistema dibuja la bandera en color? (Windows muestra solo las letras) */
      var c = document.createElement('canvas'); c.width = c.height = 20; var x = c.getContext('2d');
      x.font = '16px sans-serif'; x.textBaseline = 'top'; x.fillText(e, 0, 0);
      var d = x.getImageData(0, 0, 20, 20).data;
      for (var i = 0; i < d.length; i += 4) if (d[i + 3] && (Math.abs(d[i] - d[i + 1]) > 30 || Math.abs(d[i + 1] - d[i + 2]) > 30)) return '<span class="hp-emoji">' + e + '</span>';
    } catch (err) {}
    return null;
  }
  function heroPais(pais) {
    var hero = document.querySelector('.hero .hero-foto') && document.querySelector('.hero .wrap > div > .rotulo');
    if (!hero) return;
    var g = leer() || {}, iso = pais === 'latam' && g.iso && LATAM[g.iso] ? g.iso : null;
    var nombre, prep, ban;
    if (pais === 'ar') { nombre = 'Argentina'; prep = 'da'; ban = BANDERA.ar; }
    else if (pais === 'mx') { nombre = 'México'; prep = 'do'; ban = BANDERA.mx; }
    else if (pais === 'br') { nombre = 'Brasil'; prep = 'do'; ban = BANDERA.br; }
    else if (iso) { nombre = LATAM[iso][esPT ? 1 : 0]; prep = LATAM[iso][2]; ban = emojiBandera(iso) || BANDERA.globo; }
    else { nombre = esPT ? 'América Latina' : 'Latinoamérica'; prep = 'da'; ban = BANDERA.globo; }
    var txt = esPT ? { 'do': 'No', 'da': 'Na', 'de': 'Em' }[prep] + ' ' + nombre : 'En ' + nombre;
    var el = document.querySelector('.hero-pais');
    if (!el) { el = document.createElement('p'); el.className = 'hero-pais'; hero.parentNode.insertBefore(el, hero); }
    el.innerHTML = '<span class="hp-ban" aria-hidden="true">' + ban + '</span><span>' + txt + '</span>';
    /* Foto del hero con la bandera del país en la pared (Argentina y México; Brasil ya la tiene en pt/; el resto, sin bandera) */
    var foto = !esPT && document.querySelector('.hero-foto > img');
    if (foto) { var f = pais === 'ar' || pais === 'mx' ? 'img/hero-taller-' + pais + '.jpg' : 'img/hero-taller.jpg'; if (foto.getAttribute('src') !== f) foto.src = f; }
  }

  function archivo() { var f = location.pathname.split('/').pop(); return f || 'index.html'; }

  /* Brasil siempre en la versión preparada en portugués (no la del traductor del navegador):
     - página en español con versión propia en /pt/ (meta appro-pt con data-propia, la pone apply.py);
     - el visitante eligió portugués con la bandera, o su país es Brasil, o el navegador está en portugués;
     - si eligió español con la bandera (appro-idioma = es) se respeta; los buscadores no se redirigen. */
  function idiomaElegido() { try { return localStorage.getItem(IDIOMA); } catch (e) { return null; } }
  function destinoPT() { var m = document.querySelector('meta[name="appro-pt"]'); return m && m.hasAttribute('data-propia') ? m.getAttribute('content') : null; }
  function navegadorPT() { var l = navigator.languages && navigator.languages.length ? navigator.languages[0] : (navigator.language || ''); return /^pt\b/i.test(l || ''); }
  function irPT() { var d = destinoPT(); if (!d) return false; location.replace(d + location.search + location.hash); return true; }
  if (!esPT && !/bot|crawl|spider|slurp|lighthouse/i.test(navigator.userAgent || '')) {
    var _el = idiomaElegido(), _g = leer();
    if (_el !== 'es' && (_el === 'pt-BR' || (_g && _g.pais === 'br') || navegadorPT()) && irPT()) return;
  }

  function aplicar(pais, primera) {
    // Brasil: la primera vez abre en portugués, salvo que el visitante haya elegido idioma.
    if (pais === 'br' && !esPT && idiomaElegido() !== 'es' && !/bot|crawl|spider|slurp|lighthouse/i.test(navigator.userAgent || '') && irPT()) return;

    // Precios: pestaña del país (en PT solo está Brasil).
    if (!esPT) {
      var tab = document.querySelector('[data-tab="' + (pais === 'br' ? 'ar' : pais) + '"]');
      if (tab && pais !== 'br' && tab.getAttribute('aria-selected') !== 'true') {
        document.querySelectorAll('[data-tab]').forEach(function (x) { x.setAttribute('aria-selected', x === tab ? 'true' : 'false'); });
        document.querySelectorAll('[data-panel]').forEach(function (p) { p.hidden = p.getAttribute('data-panel') !== pais; });
      }
    }

    // Testimonios: los del país pasan al principio del primer bloque de testimonios.
    var todas = document.querySelectorAll('.cita[data-pais]');
    if (todas.length) {
      var primero = todas[0].parentNode, ancla = primero.firstChild;
      Array.prototype.forEach.call(todas, function (c) {
        if (c.getAttribute('data-pais') === pais) primero.insertBefore(c, ancla);
      });
    }

    // Logos de clientes: los del país pasan al principio.
    // En la marquesina (3 filas) se reparten al principio de cada fila y se rehace la copia del loop.
    var filas = document.querySelectorAll('.marquesina .mq-pista');
    var logos = document.querySelectorAll('.marquesina .mq-grupo:not([aria-hidden]) img[data-pais="' + pais + '"]');
    if (filas.length && logos.length) {
      var grupos = Array.prototype.map.call(filas, function (f) { return f.querySelector('.mq-grupo'); });
      var anclas = grupos.map(function (g) { return g.firstChild; });
      Array.prototype.forEach.call(logos, function (l, i) { var k = i % grupos.length; grupos[k].insertBefore(l, anclas[k]); });
      Array.prototype.forEach.call(filas, function (f, k) {
        var copia = grupos[k].cloneNode(true); copia.setAttribute('aria-hidden', 'true');
        Array.prototype.forEach.call(copia.querySelectorAll('img'), function (im) { im.alt = ''; });
        f.replaceChild(copia, f.querySelector('.mq-grupo[aria-hidden]'));
        f.style.setProperty('--n', grupos[k].children.length);
      });
    }

    heroPais(pais);

    var sel = document.querySelector('[data-pais-sel]'); if (sel) sel.value = pais;
    document.documentElement.setAttribute('data-pais', pais);
  }

  /* Páginas en español con el navegador en portugués: aviso "Este site está disponível em português" con un botón
     a la misma página en /pt/ (meta appro-pt, la pone apply.py; si la página no tiene versión PT, el inicio de /pt/).
     Sin redirección automática. No aparece si el visitante ya eligió idioma con las banderas o cerró el aviso. */
  function avisoPT() {
    if (esPT || /bot|crawl|spider|slurp|lighthouse/i.test(navigator.userAgent || '')) return;
    var meta = document.querySelector('meta[name="appro-pt"]'); if (!meta) return;
    var langs = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ''];
    if (!/^pt\b/i.test(langs[0] || '')) return;
    try { if (localStorage.getItem('appro-aviso-pt') || localStorage.getItem(IDIOMA)) return; } catch (e) {}
    var d = document.createElement('div');
    d.className = 'aviso-pt'; d.setAttribute('lang', 'pt-BR'); d.setAttribute('translate', 'no'); d.setAttribute('role', 'region'); d.setAttribute('aria-label', 'Versão em português');
    d.innerHTML = '<p>Este site está disponível em português.</p><a class="btn btn-rojo" hreflang="pt-BR" href="' + meta.getAttribute('content') + location.hash + '">Ver em português</a><button type="button" class="aviso-pt-x" aria-label="Fechar">×</button>';
    d.querySelector('a').addEventListener('click', function () { try { localStorage.setItem(IDIOMA, 'pt-BR'); } catch (e) {} });
    d.querySelector('button').addEventListener('click', function () { try { localStorage.setItem('appro-aviso-pt', '1'); } catch (e) {} d.remove(); });
    document.body.insertBefore(d, document.body.firstChild);
  }

  function init() {
    // El selector de idioma registra la elección del visitante.
    document.querySelectorAll('.idioma a').forEach(function (a) {
      a.addEventListener('click', function () { try { localStorage.setItem(IDIOMA, a.getAttribute('hreflang') || 'es'); } catch (e) {} });
    });
    var sel = document.querySelector('[data-pais-sel]');
    if (sel) sel.addEventListener('change', function () {
      var p = sel.value; guardar(p, 'manual');
      if (p === 'br' && !esPT) { try { localStorage.removeItem(IDIOMA); } catch (e) {} location.href = 'pt/' + archivo(); return; }
      if (p !== 'br' && esPT) { try { localStorage.setItem(IDIOMA, 'es'); } catch (e) {} location.href = '../' + archivo(); return; }
      aplicar(p, false);
    });
    // En las páginas en portugués el país es Brasil (bandera, rótulo, pie, partners y precios), aunque la visita
    // venga de otro país. No se guarda: al volver al español queda el país detectado o elegido. Si en /pt/ se elige
    // otro país en el pie, el sitio pasa al español con ese país (arriba).
    detectar(function (p, primera) { aplicar(esPT ? 'br' : p, primera); });
    avisoPT();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
