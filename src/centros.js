/* Páginas de centros. Sin píxel ni Clarity todavía. Lo que se escribe o se mueve queda en la pantalla
   de quien mira; la reserva la maneja el calendario de GHL. */
(function (d, w) {
  var $ = function (s) { return d.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(d.querySelectorAll(s)); };

  /* /chequeo: sin nada se ve la versión pagada; ?vista=fundador muestra la del centro fundador. */
  if (d.body.hasAttribute('data-vista')) {
    var v = new URLSearchParams(w.location.search).get('vista');
    if (v === 'fundador' || v === 'pagado') d.body.setAttribute('data-vista', v);
  }

  /* las fotos salen del repo: en local por ruta, publicada por jsDelivr */
  var local = /^(localhost|127\.0\.0\.1)$/.test(w.location.hostname) || w.location.protocol === 'file:';
  var rama = (w.__tcdCarga || {}).rama || 'main';
  $$('img[data-repo]').forEach(function (im) {
    var p = im.getAttribute('data-repo');
    im.src = local ? '../' + p : 'https://cdn.jsdelivr.net/gh/learners417/landings@' + rama + '/' + p;
  });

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

  /* la semana de tu centro: solo aritmética con los números que pone quien mira */
  var sem = $('.semana');
  if (sem) {
    var val = $('#m-valor'), n = $('#m-equipo'), h = $('#m-horas'), tu = $('#m-tuya'), eq = $('#m-resto'), filas = $('#filas');
    /* cada fila tiene 20 bloques; el orden en que se llenan es fijo, para que los huecos no salten */
    var orden = function (f) {
      var a = [], i;
      for (i = 0; i < 20; i++) a.push(i);
      return a.sort(function (x, y) { return ((x * 7 + f * 3) * 13 % 23) - ((y * 7 + f * 3) * 13 % 23) || x - y; });
    };
    var pinta = function () {
      var N = +n.value, H = +h.value, T = tu.value / 100, E = eq.value / 100, html = '', f, k, c = 0;
      for (f = 0; f < N; f++) {
        var llenos = {}, cuantos = Math.round(20 * (f ? E : T)), o = orden(f);
        for (k = 0; k < cuantos; k++) llenos[o[k]] = 1;
        html += '<div class="fila' + (f ? '' : ' tu') + '"><b>' + (f ? 'P' + (f + 1) : 'Tú') + '</b>';
        for (k = 0; k < 20; k++) {
          if (k % 4 === 0) html += '<div class="dia">';
          html += '<i style="--n:' + (c++ % 60) + '"' + (llenos[k] ? '' : ' class="libre"') + '></i>';
          if (k % 4 === 3) html += '</div>';
        }
        html += '</div>';
      }
      filas.innerHTML = html;
      var mias = H * T, resto = (N - 1) * H * E, libres = (H - mias) + (N - 1) * H * (1 - E);
      $('#v-equipo').textContent = N;
      $('#v-horas').textContent = H + ' h';
      $('#v-tuya').textContent = tu.value + ' %';
      $('#v-resto').textContent = eq.value + ' %';
      var alMes = Math.round(libres * 52 / 12);
      $('#r-libres').textContent = alMes + ' h';
      $('#v-valor').textContent = val.value + ' USD';
      var miles = function (x) { return String(x).replace(/\B(?=(\d{3})+(?!\d))/g, '.'); };
      $('#r-dinero').textContent = miles(alMes * val.value);
      var anio = $('#r-anio'); if (anio) anio.textContent = miles(alMes * val.value * 12);
      var parte = mias + resto > 0 ? mias / (mias + resto) : 0, diez = Math.round(parte * 10);
      $('#r-tuyas').textContent = parte > 0 && diez === 0 ? 'menos de 1' : diez + ' de 10';
    };
    sem.addEventListener('input', function () { sem.classList.remove('llena'); pinta(); });
    sem.classList.add('llena');
    pinta();
  }

  /* el filtro de la llamada, una pregunta por vez; al terminar aparece el calendario */
  var abierto = false;
  var abreCalendario = function () {
    var m = $('#calendario iframe');
    if (abierto || !m) return;
    abierto = true;
    m.src = m.getAttribute('data-src');
    var s = d.createElement('script');
    s.src = 'https://link.msgsndr.com/js/form_embed.js';
    d.body.appendChild(s);
  };
  var f = $('#filtro');
  if (f) {
    var pasos = $$('#filtro fieldset'), barras = $$('.avance i'), actual = 0;
    var valor = function (nom) { var e = f.querySelector('input[name="' + nom + '"]:checked'); return e ? e.value : ''; };
    var muestra = function () {
      var fin = actual >= pasos.length, eqv = valor('equipo');
      var fuera = actual === 0 && (eqv === 'solo' || eqv === 'dos' || eqv === 'mas');
      pasos.forEach(function (p, i) { p.hidden = i !== actual; });
      barras.forEach(function (b, i) { b.classList.toggle('hecho', i < actual || (!fin && i === actual)); });
      $('.avance span').textContent = fin ? 'Listo' : (actual + 1) + ' de ' + pasos.length;
      $('#sale-solo').hidden = !(actual === 0 && eqv === 'solo');
      $('#sale-dos').hidden = !(actual === 0 && eqv === 'dos');
      $('#sale-grande').hidden = !(actual === 0 && eqv === 'mas');
      $('#sale-decide').hidden = !(fin && valor('decide') === 'otra');
      $('#calendario').hidden = !fin;
      if (fin) abreCalendario();
      $('#volver').hidden = actual === 0;
      var seguir = $('#seguir');
      seguir.hidden = fin || fuera;
      seguir.disabled = !fin && !valor(pasos[actual].querySelector('input').name);
      seguir.textContent = actual === pasos.length - 1 ? 'Ver horarios' : 'Seguir';
    };
    f.addEventListener('change', muestra);
    f.addEventListener('submit', function (e) { e.preventDefault(); });
    $('#seguir').addEventListener('click', function () { actual++; muestra(); });
    $('#volver').addEventListener('click', function () { actual = Math.max(0, actual - 1); muestra(); });
    muestra();
  }

  var copiar = function (boton, texto) {
    var antes = boton.textContent;
    if (!w.navigator.clipboard) return;
    w.navigator.clipboard.writeText(texto).then(function () {
      boton.textContent = 'Copiado';
      w.setTimeout(function () { boton.textContent = antes; }, 2200);
    });
  };

  /* preparación: la ficha de los cuatro datos */
  var datos = $$('.renglon input');
  if (datos.length) {
    var cuenta = function () {
      var x = datos.filter(function (i) { return i.value !== ''; }).length;
      $('.cuenta').textContent = x === datos.length ? 'Listo: tienes los cuatro.' : 'Llevas ' + x + ' de ' + datos.length + '.';
    };
    datos.forEach(function (i) { i.addEventListener('input', cuenta); });
    cuenta();
    $('#copiar-ficha').addEventListener('click', function () {
      copiar(this, 'Mi centro, para la llamada\n' + datos.map(function (i) {
        return i.getAttribute('data-nombre') + ': ' + (i.value === '' ? 'sin dato' : i.value);
      }).join('\n'));
    });
  }

  alBajar();
})(document, window);
