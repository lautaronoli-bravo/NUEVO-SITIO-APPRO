/* APPro · interacción mobile: menú, "Leer más", barra de acción fija y carruseles.
   Todo funciona sin este archivo (el menú usa un checkbox y los carruseles son scroll-snap en CSS);
   acá solo se suman mejoras. */
(function () {
  var html = document.documentElement;
  var pt = /^pt/i.test(html.lang);
  var movil = window.matchMedia('(max-width: 760px)');
  var tablet = window.matchMedia('(max-width: 1180px)');
  function escuchar(mq, fn) { mq.addEventListener ? mq.addEventListener('change', fn) : mq.addListener(fn); }

  /* ---------- menú a pantalla completa ---------- */
  var toggle = document.getElementById('nav'), sub = document.querySelector('.menu .sub');
  var subs = document.querySelectorAll('.menu details.sub');
  /* un solo desplegable abierto a la vez; en escritorio se cierran al tocar afuera */
  subs.forEach(function (d) {
    d.addEventListener('toggle', function () {
      if (d.open && !tablet.matches) subs.forEach(function (o) { if (o !== d) o.open = false; });
    });
  });
  document.addEventListener('click', function (e) {
    if (tablet.matches) return;
    subs.forEach(function (d) { if (d.open && !d.contains(e.target)) d.open = false; });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') subs.forEach(function (d) { if (d.open && !tablet.matches) { d.open = false; d.querySelector('summary').focus(); } });
  });
  if (toggle) {
    toggle.addEventListener('change', function () {
      if (toggle.checked && tablet.matches && sub) sub.open = true;
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && toggle.checked) { toggle.checked = false; toggle.focus(); }
    });
    escuchar(tablet, function (e) { if (!e.matches) { toggle.checked = false; if (sub) sub.open = false; } });
  }

  /* ---------- video con portada: el iframe de YouTube se carga al hacer clic ---------- */
  document.querySelectorAll('.yt-portada').forEach(function (b) {
    b.addEventListener('click', function () {
      var d = document.createElement('div'); d.className = 'video';
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + b.getAttribute('data-yt') + '?autoplay=1&rel=0';
      f.title = b.getAttribute('data-titulo'); f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true;
      d.appendChild(f); b.replaceWith(d); f.focus();
    });
  });

  /* ---------- pestañas por resultado (inicio) ---------- */
  document.querySelectorAll('.resultados').forEach(function (r) {
    var tabs = [].slice.call(r.querySelectorAll('[role=tab]'));
    function activar(t, foco) {
      tabs.forEach(function (x) {
        var on = x === t; x.setAttribute('aria-selected', on ? 'true' : 'false'); x.tabIndex = on ? 0 : -1;
        var p = document.getElementById(x.getAttribute('aria-controls')); if (p) p.hidden = !on;
      });
      if (foco) t.focus();
      if (t.scrollIntoView && t.parentNode.scrollWidth > t.parentNode.clientWidth) t.scrollIntoView({ block: 'nearest', inline: 'center', behavior: 'smooth' });
    }
    /* barra "anterior / siguiente" de cada tarjeta y deslizar con el dedo */
    function ir(k, desde) {
      var t = r.querySelector('#res-t-' + k); if (!t) return;
      activar(t);
      var top = r.getBoundingClientRect().top;
      if (desde && top < 0) r.scrollIntoView({ block: 'start', behavior: 'smooth' });
    }
    r.addEventListener('click', function (e) {
      var b = e.target.closest('[data-ir]'); if (b) ir(b.getAttribute('data-ir'), true);
    });
    var x0 = null, y0 = null;
    r.addEventListener('touchstart', function (e) { if (!e.target.closest('.res-panel')) return; x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
    r.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0; x0 = null;
      if (Math.abs(dx) < 60 || Math.abs(dx) < Math.abs(dy) * 1.5) return;
      var i = tabs.findIndex(function (t) { return t.getAttribute('aria-selected') === 'true'; });
      activar(tabs[(i + (dx < 0 ? 1 : -1) + tabs.length) % tabs.length]);
    }, { passive: true });
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { activar(t); });
      t.addEventListener('keydown', function (e) {
        var n = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (n) { e.preventDefault(); activar(tabs[(i + n + tabs.length) % tabs.length], true); }
      });
    });
  });

  /* ---------- "Leer más" en la bajada del hero ---------- */
  document.querySelectorAll('.leer-mas').forEach(function (b) {
    var p = document.getElementById(b.getAttribute('aria-controls'));
    if (!p) return;
    function revisar() {
      /* si el texto entra en 3 líneas, no hace falta el botón */
      if (b.getAttribute('aria-expanded') === 'true') return;
      b.hidden = movil.matches && p.scrollHeight <= p.clientHeight + 2;
    }
    b.addEventListener('click', function () {
      var abrir = b.getAttribute('aria-expanded') !== 'true';
      b.setAttribute('aria-expanded', abrir ? 'true' : 'false');
      p.classList.toggle('abierta', abrir);
    });
    revisar(); escuchar(movil, revisar);
  });

  /* ---------- barra de acción: se esconde al bajar y vuelve al subir ---------- */
  var barra = document.querySelector('.barra-accion');
  if (barra) {
    var cierre = document.querySelector('.cierre'), y0 = window.scrollY, bajando = false, enCierre = false, pend = false;
    function actualizar() {
      pend = false;
      var y = window.scrollY, dy = y - y0;
      if (Math.abs(dy) > 8) { bajando = dy > 0; y0 = y; }
      barra.classList.toggle('oculta', (bajando && y > 240) || enCierre || (toggle && toggle.checked));
    }
    window.addEventListener('scroll', function () { if (!pend) { pend = true; requestAnimationFrame(actualizar); } }, { passive: true });
    if (toggle) toggle.addEventListener('change', actualizar);
    /* la banda roja de cierre ya tiene los mismos botones */
    if (cierre && 'IntersectionObserver' in window) {
      new IntersectionObserver(function (es) { enCierre = es[0].isIntersecting; actualizar(); }, { threshold: 0.25 }).observe(cierre);
    }
  }

  /* ---------- carruseles (solo mobile): barra "← · 1 de N · Siguiente →", puntos y teclado ---------- */
  document.querySelectorAll('.carrusel').forEach(function (c) {
    var items = Array.prototype.slice.call(c.children);
    if (items.length < 2) return;
    var esPlan = c.hasAttribute('data-contador');
    function nombre(it) {
      var h = it.querySelector('.erp-plan > .rotulo, .plan > .rotulo') || it.querySelector('h3,h4,strong,b');
      var im = it.tagName === 'IMG' ? it : it.querySelector('img');
      var t = h ? h.textContent : (im && im.alt ? im.alt.split(':').pop() : '');
      t = (t || '').replace(/\s+/g, ' ').trim(); t = t.charAt(0).toUpperCase() + t.slice(1);
      return t.length > 30 ? t.slice(0, 28).trim() + '…' : t;
    }
    var nav = document.createElement('div'); nav.className = 'res-nav carrusel-nav';
    var ant = document.createElement('button'); ant.type = 'button'; ant.className = 'res-ant'; ant.textContent = '←';
    var mid = document.createElement('div'); mid.className = 'res-cuenta';
    var cont = document.createElement('span'); mid.appendChild(cont);
    var pts = document.createElement('div'); pts.className = 'res-puntos'; mid.appendChild(pts);
    var sig = document.createElement('button'); sig.type = 'button'; sig.className = 'res-sig';
    var sigS = document.createElement('small'); sigS.textContent = pt ? 'Próximo' : 'Siguiente';
    var sigT = document.createElement('span'); sig.appendChild(sigS); sig.appendChild(sigT);
    nav.appendChild(ant); nav.appendChild(mid); nav.appendChild(sig);
    c.parentNode.insertBefore(nav, c.nextSibling);

    var titulo = c.closest('section') && c.closest('section').querySelector('h2');
    var actual = -1, orden = items, puntos = [], ordenado = false;
    function ordenar() {
      /* el orden visual puede diferir del DOM (plan Popular primero) */
      ordenado = c.clientWidth > 0;
      orden = items.slice().sort(function (a, b) { return a.offsetLeft - b.offsetLeft; });
      pts.textContent = ''; puntos = orden.map(function (it, i) {
        var d = document.createElement('button'); d.type = 'button'; d.className = 'res-punto';
        d.setAttribute('aria-label', nombre(it) || String(i + 1));
        d.addEventListener('click', function () { ir(i); }); pts.appendChild(d); return d;
      });
      actual = -1;
    }
    function ir(n) {
      var d = n - actual; calcular(); n = actual + d;
      n = (n + orden.length) % orden.length;
      var pad = parseFloat(getComputedStyle(c).paddingLeft) || 0;
      c.scrollTo({ left: orden[n].offsetLeft - pad, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    }
    function marcar(n) {
      if (n === actual) return; actual = n;
      puntos.forEach(function (p, i) { p.classList.toggle('on', i === n); });
      cont.textContent = (esPlan ? (pt ? 'Plano ' : 'Plan ') : '') + (n + 1) + ' de ' + orden.length;
      var s = orden[(n + 1) % orden.length], a = orden[(n - 1 + orden.length) % orden.length];
      var ns = nombre(s); sigT.textContent = (ns || (pt ? 'Próximo' : 'Siguiente')) + ' ';
      var bb = document.createElement('b'); bb.textContent = '→'; sigT.appendChild(bb);
      sig.setAttribute('aria-label', (pt ? 'Próximo: ' : 'Siguiente: ') + (ns || (n + 2)));
      ant.setAttribute('aria-label', 'Anterior: ' + (nombre(a) || n));
    }
    function calcular() {
      if (!movil.matches || !c.clientWidth) return;
      var nuevo = items.slice().sort(function (a, b) { return a.offsetLeft - b.offsetLeft; });
      if (!ordenado || nuevo.some(function (it, i) { return it !== orden[i]; })) ordenar();
      var pad = parseFloat(getComputedStyle(c).paddingLeft) || 0, x = c.scrollLeft + pad, n = 0, mejor = Infinity;
      if (c.scrollLeft >= c.scrollWidth - c.clientWidth - 2) n = orden.length - 1;
      else orden.forEach(function (it, i) { var d = Math.abs(it.offsetLeft - x); if (d < mejor) { mejor = d; n = i; } });
      marcar(n);
    }
    ant.addEventListener('click', function () { ir(actual - 1); });
    sig.addEventListener('click', function () { ir(actual + 1); });
    function modo() {
      if (movil.matches) {
        c.setAttribute('tabindex', '0'); c.setAttribute('role', 'region');
        if (titulo) c.setAttribute('aria-label', titulo.textContent.trim());
        ordenar();
      } else { c.removeAttribute('tabindex'); c.removeAttribute('role'); c.removeAttribute('aria-label'); }
      calcular();
    }
    var pend = false;
    c.addEventListener('scroll', function () { if (!pend) { pend = true; requestAnimationFrame(function () { pend = false; calcular(); }); } }, { passive: true });
    ordenar(); marcar(0); modo(); escuchar(movil, modo);
    /* al mostrarse (pestaña de país) se recalcula el orden visual */
    if (window.ResizeObserver) new ResizeObserver(function () { calcular(); }).observe(c);
  });
})();
