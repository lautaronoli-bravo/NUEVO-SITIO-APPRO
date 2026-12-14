/* APPro · motion. Para revertir: quitar motion.css y motion.js del <head>. */
(function () {
  window.__motion = true;
  var html = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* barra de progreso + cabecera compacta + WhatsApp después del hero */
  var bar = document.createElement('div'); bar.className = 'tacometro'; bar.setAttribute('aria-hidden', 'true');
  document.body.appendChild(bar);
  var cab = document.querySelector('.cab'), wa = document.querySelector('.wa'), hero = document.querySelector('.hero');
  function onScroll() {
    var h = document.documentElement.scrollHeight - innerHeight;
    bar.style.setProperty('--prog', h > 0 ? Math.min(1, scrollY / h) : 0);
    if (cab) cab.classList.toggle('compacta', scrollY > 40);
    if (wa) wa.classList.toggle('on', !hero || scrollY > hero.offsetHeight * 0.6);
  }
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* líneas de velocidad en el hero */
  if (hero && !reduce) {
    var v = document.createElement('div'); v.className = 'vel'; v.setAttribute('aria-hidden', 'true');
    v.innerHTML = '<i></i><i></i><i></i>'; hero.insertBefore(v, hero.firstChild);
  }

  /* marcar elementos que entran al hacer scroll (fuera del hero) */
  var sel = [
    ['.sec .rotulo, .articulo .rotulo', ''], ['.sec .display, .cierre .display', ''], ['.titulo .bajada', 'sube'],
    ['.grilla > *, .telefonos > *, .faq > div, .filas > div', 'sube'], ['.dos > div', ''], ['.lista-check', ''],
    ['.marcas img', 'escala'], ['.franja img', 'escala'], ['.sec .video', 'escala'], ['.articulo > p, .articulo > ul, .articulo > h2, .articulo > h3', 'sube'],
    ['.articulo .portada', 'barrido']
  ];
  sel.forEach(function (s) {
    document.querySelectorAll(s[0]).forEach(function (el) {
      if (el.closest('.hero') || el.closest('.proceso .telefono') || el.hasAttribute('data-r')) return;
      el.setAttribute('data-r', s[1]);
    });
  });
  /* escalonado dentro de cada contenedor */
  document.querySelectorAll('.grilla, .telefonos, .faq, .filas, .marcas, .dos, .franja .wrap').forEach(function (p) {
    var i = 0; Array.prototype.forEach.call(p.children, function (c) { if (c.hasAttribute('data-r')) c.style.setProperty('--i', Math.min(i++, 8)); });
  });
  document.querySelectorAll('.lista-check').forEach(function (l) {
    Array.prototype.forEach.call(l.children, function (li, j) { li.style.setProperty('--j', j); });
  });
  document.querySelectorAll('.linea-top').forEach(function (l) { if (!l.hasAttribute('data-r')) l.setAttribute('data-r', 'sube'); });

  /* contador de cifras */
  function contar(b) {
    var txt = b.textContent.trim(), m = txt.match(/^(\D*)([\d.,]+)(.*)$/);
    if (!m || reduce) return;
    var pre = m[1], num = parseFloat(m[2].replace(/\./g, '').replace(',', '.')), suf = m[3], miles = /\./.test(m[2]);
    var t0 = null, dur = 1300;
    function fmt(n) { var s = Math.round(n).toString(); return miles ? s.replace(/\B(?=(\d{3})+(?!\d))/g, '.') : s; }
    function step(t) { if (!t0) t0 = t; var k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 4);
      b.textContent = pre + fmt(num * e) + suf; if (k < 1) requestAnimationFrame(step); else b.textContent = txt; }
    b.textContent = pre + '0' + suf; requestAnimationFrame(step);
  }
  document.querySelectorAll('.stat').forEach(function (s) { s.setAttribute('data-r', 'sube'); });

  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      if (porPadre.has(e.target)) { porPadre.get(e.target).forEach(function (c) { c.classList.add('in'); }); if (!e.target.hasAttribute('data-r')) { io.unobserve(e.target); return; } }
      e.target.classList.add('in');
      if (e.target.classList.contains('stat')) { var b = e.target.querySelector('b'); if (b) contar(b); }
      io.unobserve(e.target);
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
  /* lo que se revela con clip-path no "intersecta" mientras está recortado: se observa a su contenedor */
  var porPadre = new Map();
  document.querySelectorAll('[data-r], .cierre').forEach(function (el) {
    if (el.classList.contains('display') || el.getAttribute('data-r') === 'barrido') {
      var p = el.parentElement; if (!porPadre.has(p)) { porPadre.set(p, []); io.observe(p); } porPadre.get(p).push(el);
    } else io.observe(el);
  });

  /* PROCESO: la pista avanza con el scroll y el celular arma la orden */
  var pr = document.querySelector('.proceso');
  if (pr) {
    var pista = pr.querySelector('.pista'), pasos = pr.querySelectorAll('.paso'), tel = pr.querySelector('.telefono'),
        vistas = pr.querySelectorAll('.vista'), barras = pr.querySelectorAll('.barra-pasos i'), actual = -1;
    function activar(n) {
      if (n === actual) return; actual = n;
      tel.setAttribute('data-step', n);
      pasos.forEach(function (p, i) { p.classList.toggle('on', i <= n); });
      vistas.forEach(function (v, i) { v.classList.toggle('on', i === n); });
      pr.querySelectorAll('.barra-pasos').forEach(function (bp) { Array.prototype.forEach.call(bp.children, function (x, i) { x.classList.toggle('ok', i <= n); }); });
    }
    var desk = window.matchMedia('(min-width: 960px)');
    var timer = null, visible = false;
    function porScroll() {
      if (!desk.matches) return;
      var r = pista.getBoundingClientRect(), mid = innerHeight * 0.55;
      var p = Math.max(0, Math.min(1, (mid - r.top) / r.height));
      pista.style.setProperty('--p', p);
      var n = 0; pasos.forEach(function (s, i) { if (s.getBoundingClientRect().top < mid) n = i; });
      activar(n);
    }
    function auto() {
      clearInterval(timer);
      if (desk.matches || !visible) return;
      timer = setInterval(function () { var n = (actual + 1) % pasos.length; activar(n); pista.style.setProperty('--p', (n + 1) / pasos.length); }, reduce ? 4000 : 3000);
    }
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting; auto(); }, { threshold: 0.3 }).observe(pr);
    addEventListener('scroll', porScroll, { passive: true });
    desk.addEventListener ? desk.addEventListener('change', function () { porScroll(); auto(); }) : 0;
    pasos.forEach(function (p, i) { p.addEventListener('click', function () { activar(i); pista.style.setProperty('--p', (i + 1) / pasos.length); auto(); }); });
    activar(0); porScroll();
  }
})();
