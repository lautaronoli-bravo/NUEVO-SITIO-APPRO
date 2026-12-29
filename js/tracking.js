/* APPro · aviso de cookies y etiquetas de seguimiento.
   Ninguna etiqueta externa se carga hasta que el visitante acepta su categoría.
   La elección se guarda en localStorage ("appro-consent") y se puede cambiar
   desde "Configurar cookies" en el pie (cualquier elemento con [data-cookies]).

   Estadísticas: Hotjar, Yandex Metrica y Google Tag Manager (analytics_storage).
   Marketing:    Meta Pixel, Perfit y Google Tag Manager (ad_storage). */
(function () {
  var IDS = {
    gtm: ['GTM-PF42HH75'],
    metaPixel: '1760549641174044',
    hotjar: 2519760,
    yandex: 83423674,
    perfit: 'https://optin.myperfit.com/res/js/bravosm/v62vJLfD.js'
  };
  var CLAVE = 'appro-consent', VERSION = 1;
  var pt = /^pt/i.test(document.documentElement.lang);
  var TX = pt ? {
    t: 'Usamos cookies', p: 'Usamos cookies próprios e de terceiros para medir o uso do site e mostrar anúncios relevantes. Você pode aceitar todos, recusar ou escolher.',
    acc: 'Aceitar todos', rech: 'Recusar', conf: 'Configurar', guardar: 'Salvar escolha',
    est: 'Estatísticas', estD: 'Hotjar, Yandex Metrica e Google Analytics: como o site é usado.',
    mkt: 'Marketing', mktD: 'Meta Pixel, Google Ads, Perfit e vídeos do Instagram: anúncios, campanhas e conteúdo.',
    nec: 'Necessários', necD: 'Preferências de tema e de cookies. Sempre ativos.', pol: 'Política de cookies', polUrl: 'cookies-br.html'
  } : {
    t: 'Usamos cookies', p: 'Usamos cookies propias y de terceros para medir el uso del sitio y mostrar anuncios relevantes. Podés aceptar todas, rechazarlas o elegir.',
    acc: 'Aceptar todas', rech: 'Rechazar', conf: 'Configurar', guardar: 'Guardar elección',
    est: 'Estadísticas', estD: 'Hotjar, Yandex Metrica y Google Analytics: cómo se usa el sitio.',
    mkt: 'Marketing', mktD: 'Meta Pixel, Google Ads, Perfit y videos de Instagram: anuncios, campañas y contenido.',
    nec: 'Necesarias', necD: 'Preferencias de tema y de cookies. Siempre activas.', pol: 'Política de cookies', polUrl: 'cookies-ue.html'
  };

  function leer() { try { var c = JSON.parse(localStorage.getItem(CLAVE)); return c && c.v === VERSION ? c : null; } catch (e) { return null; } }
  function guardar(est, mkt) { var c = { v: VERSION, est: !!est, mkt: !!mkt, fecha: new Date().toISOString().slice(0, 10) }; try { localStorage.setItem(CLAVE, JSON.stringify(c)); } catch (e) {} return c; }
  function script(src) { var s = document.createElement('script'); s.async = true; s.src = src; document.head.appendChild(s); }

  /* Google Consent Mode: todo denegado hasta que el visitante elige */
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  gtag('consent', 'default', { analytics_storage: 'denied', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' });

  var cargado = {};
  function aplicar(c) {
    gtag('consent', 'update', {
      analytics_storage: c.est ? 'granted' : 'denied',
      ad_storage: c.mkt ? 'granted' : 'denied', ad_user_data: c.mkt ? 'granted' : 'denied', ad_personalization: c.mkt ? 'granted' : 'denied'
    });
    if ((c.est || c.mkt) && !cargado.gtm) {
      cargado.gtm = 1;
      window.dataLayer.push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
      IDS.gtm.forEach(function (id) { script('https://www.googletagmanager.com/gtm.js?id=' + id); });
    }
    if (c.est && !cargado.est) {
      cargado.est = 1;
      /* Hotjar */
      (function (h, o, t, j, a, r) {
        h.hj = h.hj || function () { (h.hj.q = h.hj.q || []).push(arguments); };
        h._hjSettings = { hjid: IDS.hotjar, hjsv: 6 };
        script(t + h._hjSettings.hjid + j + h._hjSettings.hjsv);
      })(window, document, 'https://static.hotjar.com/c/hotjar-', '.js?sv=');
      /* Yandex Metrica */
      window.ym = window.ym || function () { (window.ym.a = window.ym.a || []).push(arguments); };
      window.ym.l = 1 * new Date();
      script('https://mc.yandex.ru/metrika/tag.js');
      window.ym(IDS.yandex, 'init', { clickmap: true, trackLinks: true, accurateTrackBounce: true });
    }
    if (c.mkt && !cargado.mkt) {
      cargado.mkt = 1;
      /* Meta Pixel */
      (function (f) {
        if (f.fbq) return;
        var n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
        if (!f._fbq) f._fbq = n; n.push = n; n.loaded = true; n.version = '2.0'; n.queue = [];
        script('https://connect.facebook.net/en_US/fbevents.js');
      })(window);
      window.fbq('init', IDS.metaPixel);
      evento('PageView');
      /* Perfit (suscripción por email) */
      script(IDS.perfit);
      /* Reels de Instagram (.ig-reel[data-ig]): se insertan recién con consentimiento de Marketing.
         Instagram no permite reproducción automática: el visitante toca play. */
      var reels = document.querySelectorAll('.ig-reel[data-ig]');
      if (reels.length) {
        reels.forEach(function (el) {
          var u = el.getAttribute('data-ig');
          el.innerHTML = '<blockquote class="instagram-media" data-instgrm-permalink="' + u + '?utm_source=ig_embed" data-instgrm-version="14" style="width:100%;max-width:540px;min-width:280px;margin:0 auto"><a href="' + u + '" target="_blank" rel="noopener">Instagram</a></blockquote>';
        });
        script('https://www.instagram.com/embed.js');
      }
      /* Publicaciones de LinkedIn (.li-post[data-li] con el urn de la actividad): iframe oficial de LinkedIn,
         solo con consentimiento de Marketing. Solo se aceptan urn con el formato de LinkedIn. */
      document.querySelectorAll('.li-post[data-li]').forEach(function (el) {
        var urn = el.getAttribute('data-li');
        if (!/^urn:li:(activity|share|ugcPost):[0-9]+$/.test(urn)) return;
        /* El iframe va dentro de un marco fijo (sin scroll) posicionado en el video:
           el texto de la publicación queda oculto arriba (LinkedIn no deja moverse adentro del iframe). */
        el.innerHTML = '<div class="li-marco"><iframe src="https://www.linkedin.com/embed/feed/update/' + urn + '" title="LinkedIn" allowfullscreen></iframe></div>';
        var m = el.firstChild, f = m.firstChild;
        /* data-medidas "ancho:alto:inicioVideo,…": el iframe toma el alto real del post y el marco muestra
           desde el video hasta las reacciones. Sin medidas, el marco arranca abajo. */
        var med = (el.getAttribute('data-medidas') || '').split(',').filter(Boolean).map(function (x) { return x.split(':').map(Number); });
        function ajustar() {
          if (med.length) {
            var w = el.clientWidth, i = 0;
            while (i < med.length - 2 && w > med[i + 1][0]) i++;
            var a = med[i], b = med[i + 1] || a, t = b[0] === a[0] ? 0 : Math.max(0, Math.min(1, (w - a[0]) / (b[0] - a[0])));
            var alto = Math.round(a[1] + (b[1] - a[1]) * t), video = Math.round(a[2] + (b[2] - a[2]) * t);
            f.style.height = (alto + 20) + 'px'; m.style.height = (alto + 20 - video - 2) + 'px';
          }
          abajo();
        }
        /* Alineado abajo; en las tarjetas .eventos se descuenta el margen blanco del final del iframe (≈40px) para que el pie quede en la base. */
        function abajo() { m.scrollTop = m.scrollHeight - m.clientHeight - (el.closest('.eventos') ? 40 : 0); }
        ajustar(); f.addEventListener('load', function () { ajustar(); setTimeout(ajustar, 800); });
        /* En las tarjetas .eventos el marco toma el alto de la tarjeta: se vuelve a alinear abajo si cambia. */
        if (window.ResizeObserver) new ResizeObserver(abajo).observe(m);
        window.addEventListener('resize', ajustar);
      });
    }
  }

  /* ---------- eventos de Meta: Pixel (navegador) + Conversions API (servidor, /api/meta-evento) ----------
     Los dos llevan el mismo event_id y Meta los cuenta una sola vez. Solo con consentimiento de Marketing.
     La función de Vercel solo existe en approerp.com (y los dominios que redirigen) y en los deploys de Vercel (no en GitHub Pages). */
  var CAPI = /(^|\.)autopartespro\.com$|\.vercel\.app$/.test(location.hostname);
  function cookie(n) { var m = document.cookie.match('(?:^|; )' + n + '=([^;]*)'); return m ? decodeURIComponent(m[1]) : undefined; }
  function idEvento() { return (window.crypto && crypto.randomUUID) ? crypto.randomUUID() : Date.now() + '-' + Math.random().toString(36).slice(2); }
  function evento(nombre) {
    var c = leer(); if (!c || !c.mkt) return;
    var id = idEvento();
    if (window.fbq) window.fbq('track', nombre, {}, { eventID: id });
    if (!CAPI || !window.fetch) return;
    try {
      fetch('/api/meta-evento', { method: 'POST', keepalive: true, headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ event_name: nombre, event_id: id, event_source_url: location.href.split('#')[0], fbp: cookie('_fbp'), fbc: cookie('_fbc') }) })
        .catch(function () {});
    } catch (e) {}
  }
  /* Contact: botones de WhatsApp · clic_demo: enlaces a la demo (sin evento de Meta; el Lead se envía al confirmarse la reserva) */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]'); if (!a) return;
    var h = a.getAttribute('href');
    if (/wa\.me\/|api\.whatsapp\.com|wa\.link\//.test(h)) evento('Contact');
    else if (/solicitud-de-demo\.html|calendly\.com\//.test(h)) window.dataLayer.push({ event: 'clic_demo' });
  }, true);

  /* ---------- aviso ---------- */
  var caja;
  function cerrar() { if (caja) { caja.remove(); caja = null; } }
  function mostrar(conf) {
    cerrar();
    var c = leer() || { est: false, mkt: false };
    caja = document.createElement('div');
    caja.className = 'cookies'; caja.setAttribute('role', 'dialog'); caja.setAttribute('aria-live', 'polite'); caja.setAttribute('aria-label', TX.t);
    caja.innerHTML = '<div class="cookies-in"><p class="cookies-t">' + TX.t + '</p><p>' + TX.p + ' <a href="' + TX.polUrl + '">' + TX.pol + '</a></p>'
      + '<div class="cookies-op"' + (conf ? '' : ' hidden') + '>'
      + '<label><input type="checkbox" checked disabled> <span><b>' + TX.nec + '</b>' + TX.necD + '</span></label>'
      + '<label><input type="checkbox" data-c="est"' + (c.est ? ' checked' : '') + '> <span><b>' + TX.est + '</b>' + TX.estD + '</span></label>'
      + '<label><input type="checkbox" data-c="mkt"' + (c.mkt ? ' checked' : '') + '> <span><b>' + TX.mkt + '</b>' + TX.mktD + '</span></label></div>'
      + '<div class="cookies-bt"><button type="button" class="btn btn-rojo" data-a="acc">' + TX.acc + '</button>'
      + '<button type="button" class="btn btn-linea" data-a="rech">' + TX.rech + '</button>'
      + '<button type="button" class="cookies-conf" data-a="conf">' + (conf ? TX.guardar : TX.conf) + '</button></div></div>';
    document.body.appendChild(caja);
    caja.addEventListener('click', function (e) {
      var a = e.target.closest('[data-a]'); if (!a) return;
      var op = caja.querySelector('.cookies-op'), k = a.getAttribute('data-a');
      if (k === 'acc') { aplicar(guardar(true, true)); cerrar(); }
      else if (k === 'rech') { aplicar(guardar(false, false)); cerrar(); }
      else if (op.hidden) { op.hidden = false; a.textContent = TX.guardar; }
      else {
        aplicar(guardar(caja.querySelector('[data-c=est]').checked, caja.querySelector('[data-c=mkt]').checked));
        cerrar();
      }
    });
  }

  function iniciar() {
    var c = leer();
    if (c) aplicar(c); else mostrar(false);
    document.addEventListener('click', function (e) {
      var l = e.target.closest('[data-cookies]'); if (!l) return;
      e.preventDefault(); mostrar(true);
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar); else iniciar();
})();
