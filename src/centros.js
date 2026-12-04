/* Páginas de centros (borrador). No manda datos a ningún lado: sin píxel, sin Clarity, sin envíos. */
(function (d, w) {
  var $ = function (s) { return d.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(d.querySelectorAll(s)); };
  d.documentElement.classList.add('js');

  /* /chequeo: ?vista=fundador | pagado | equipo. Sin nada, se ven las dos versiones (para revisar). */
  if (d.body.hasAttribute('data-vista')) {
    var v = new URLSearchParams(w.location.search).get('vista');
    if (v === 'fundador' || v === 'pagado' || v === 'equipo') d.body.setAttribute('data-vista', v);
  }

  /* el hilo de oro: avanza con la página; su hito se vuelve bandera al llegar a la oferta */
  var hilo = $('.hilo'), meta = $('#oferta'), fija = $('.fija'), agenda = $('#agenda'), cab = $('.cabecera');
  function alBajar() {
    var max = d.documentElement.scrollHeight - w.innerHeight;
    if (hilo) {
      hilo.style.setProperty('--p', max > 0 ? Math.min(1, w.scrollY / max).toFixed(4) : 0);
      if (meta) hilo.classList.toggle('cumbre', meta.getBoundingClientRect().top < w.innerHeight * 0.6);
    }
    if (fija && agenda && cab) {
      fija.classList.toggle('fuera', cab.getBoundingClientRect().bottom > 80 || agenda.getBoundingClientRect().top < w.innerHeight * 0.85);
    }
  }
  w.addEventListener('scroll', alBajar, { passive: true });
  w.addEventListener('resize', alBajar);
  alBajar();

  /* lo que llega al bajar */
  if ('IntersectionObserver' in w) {
    var ojo = new IntersectionObserver(function (en) {
      en.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('visto'); ojo.unobserve(x.target); } });
    }, { threshold: 0.2 });
    $$('.entra, .hitos li').forEach(function (e) { ojo.observe(e); });
  } else {
    $$('.entra, .hitos li').forEach(function (e) { e.classList.add('visto'); });
  }

  /* el diagrama del centro: hoy / con sistemas */
  var dia = $('.diagrama');
  if (dia) {
    $$('.conmuta button').forEach(function (b) {
      b.addEventListener('click', function () {
        var despues = b.getAttribute('data-estado') === 'despues';
        dia.classList.toggle('despues', despues);
        $$('.conmuta button').forEach(function (o) { o.setAttribute('aria-pressed', String(o === b)); });
        dia.querySelector('.yo text').textContent = despues ? 'Centro' : 'Tú';
        dia.querySelector('figcaption').textContent = despues ? 'Cada parte tiene quién y cómo.' : 'Todo pasa por ti.';
      });
    });
  }

  /* el filtro de la llamada (vista previa: en GHL pasa a ser las preguntas del calendario) */
  var f = $('#filtro');
  if (f) {
    var valor = function (n) { var e = f.querySelector('input[name="' + n + '"]:checked'); return e ? e.value : ''; };
    var evalua = function () {
      var eq = valor('equipo'), fa = valor('facturacion'), de = valor('decide');
      var pasa = (eq === '3a5' || eq === '6a15');
      $('#sale-solo').hidden = eq !== 'solo';
      $('#sale-dos').hidden = eq !== 'dos';
      $('#sale-grande').hidden = eq !== 'mas';
      $('#resto').hidden = !!eq && !pasa;
      $('#sale-decide').hidden = !(pasa && de === 'otra');
      $('#calendario').hidden = !(pasa && fa && de);
      $('#falta-responder').hidden = !(!eq || (pasa && !(fa && de)));
    };
    f.addEventListener('change', evalua);
    f.addEventListener('submit', function (e) { e.preventDefault(); });
    evalua();
  }

  /* preparación: cuántos datos ya tienes a mano */
  var traer = $$('.traer input');
  if (traer.length) {
    var cuenta = function () {
      var n = traer.filter(function (i) { return i.checked; }).length;
      $('.cuenta').textContent = n === traer.length ? 'Listo: tienes los cuatro a mano.' : 'Tienes ' + n + ' de ' + traer.length + ' a mano.';
    };
    traer.forEach(function (i) { i.addEventListener('change', cuenta); });
    cuenta();
  }

  /* el enlace del formulario para el equipo */
  var copia = $('#copiar-equipo');
  if (copia) {
    copia.addEventListener('click', function () {
      var url = w.location.origin + w.location.pathname + '?vista=equipo';
      if (w.navigator.clipboard) w.navigator.clipboard.writeText(url).then(function () { copia.textContent = 'Enlace copiado'; });
    });
  }
})(document, window);
