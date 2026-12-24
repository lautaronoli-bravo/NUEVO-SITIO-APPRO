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
  function guardar(pais, fuente) { try { localStorage.setItem(CLAVE, JSON.stringify({ pais: pais, fuente: fuente })); } catch (e) {} }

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
    function fin(p, fuente) { if (hecho) return; hecho = true; guardar(p, fuente); listo(p, true); }
    var raiz = esPT ? '../' : '';
    if (window.fetch && /(^|\.)(autopartespro\.com|approerp\.com(\.br)?)$|\.vercel\.app$/.test(location.hostname)) {
      var t = setTimeout(function () { fin(porNavegador(), 'navegador'); }, 1500);
      fetch('/api/pais').then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
        clearTimeout(t); fin(grupo(d && d.pais) || porNavegador(), 'auto');
      }).catch(function () { clearTimeout(t); fin(porNavegador(), 'navegador'); });
    } else { fin(porNavegador(), 'navegador'); }
  }

  function archivo() { var f = location.pathname.split('/').pop(); return f || 'index.html'; }

  function aplicar(pais, primera) {
    // Brasil: la primera vez abre en portugués, salvo que el visitante haya elegido idioma.
    var idioma = null; try { idioma = localStorage.getItem(IDIOMA); } catch (e) {}
    if (pais === 'br' && !esPT && primera && !idioma) { location.replace('pt/' + archivo() + location.hash); return; }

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

    var sel = document.querySelector('[data-pais-sel]'); if (sel) sel.value = pais;
    document.documentElement.setAttribute('data-pais', pais);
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
    detectar(aplicar);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
