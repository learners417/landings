/* Piel orgánica · los libros (dic 2026). El hilo de oro, el estante vivo, la obra de siete niveles y el sello.
   Solo actúa en <body class="organico">. Sin movimiento si la persona lo pidió así. */
(function () {
  var d = document, b = d.body;
  if (!b || !b.classList.contains('organico')) return;
  var quieto = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  /* cada libro: su parte de la obra, su libertad, su color (tokens.json) y dónde cae su capa en el medallón (% desde arriba, alto) */
  var L = {
    lago:       ['Los cimientos',     'tu libertad mental',      '#2B4E68', 80,   16],
    sanadores:  ['La estructura',     'tu libertad física',      '#3F5450', 71.5, 8.5],
    viento:     ['La envolvente',     'tu libertad emocional',   '#B48B3F', 64,   7.5],
    rio:        ['Las instalaciones', 'tu libertad energética',  '#46979E', 57,   7],
    montana:    ['El presupuesto',    'tu libertad financiera',  '#904932', 49.5, 7],
    bosque:     ['La vida útil',      'tu libertad de tiempo',   '#294637', 42.5, 7],
    heroe:      ['El eje',            'tu libertad espiritual',  '#B56851', 37.5, 5],
    libertades: ['El plano',          'las siete, juntas',       '#8A5049', 27,   9.5]
  };

  /* los dibujos que pone el armado (medallones): del repo, de la rama que se está mirando */
  var rama = (window.__tcdCarga || {}).rama || 'main';
  d.querySelectorAll('img[data-org]').forEach(function (im) {
    var p = im.getAttribute('data-org');
    im.src = 'https://cdn.jsdelivr.net/gh/learners417/landings@' + rama + '/' + p;
    im.addEventListener('error', function () { if (im.src.indexOf('raw.githubusercontent') < 0) im.src = 'https://raw.githubusercontent.com/learners417/landings/' + rama + '/' + p; }, { once: true });
  });

  /* 1 · el hilo de oro, debajo de la barra. En los capítulos avanza por página leída */
  var top = d.querySelector('.top, .lector-top');
  if (top) {
    var hilo = d.createElement('div');
    hilo.className = 'hilo'; hilo.setAttribute('aria-hidden', 'true');
    hilo.innerHTML = '<i></i><b></b><svg viewBox="0 0 13 15"><path d="M2 14.5V1"/><path d="M2 1.5h9L8.4 4.2 11 7H2z"/></svg>';
    top.appendChild(hilo);
    var obra = d.getElementById('obra') || d.querySelector('.colofon, .cierre'), lector = d.querySelector('main.lector'), tic = false;
    var medir = function () {
      tic = false;
      if (lector) {
        var hs = lector.querySelectorAll('.hoja'), n = 0;
        hs.forEach(function (x, k) { if (x.classList.contains('on')) n = k; });
        hilo.style.setProperty('--p', hs.length > 1 ? (n / (hs.length - 1)).toFixed(4) : 0);
        hilo.classList.toggle('cumbre', hs.length > 1 && n === hs.length - 1);
        return;
      }
      var h = d.documentElement, max = h.scrollHeight - window.innerHeight, y = window.scrollY || h.scrollTop || 0;
      hilo.style.setProperty('--p', max > 0 ? Math.max(0, Math.min(1, y / max)).toFixed(4) : 0);
      if (obra) hilo.classList.toggle('cumbre', obra.getBoundingClientRect().top < window.innerHeight * .6);
    };
    if (lector && 'MutationObserver' in window) new MutationObserver(medir).observe(lector, { subtree: true, attributes: true, attributeFilter: ['class'] });
    window.addEventListener('scroll', function () { if (!tic) { tic = true; requestAnimationFrame(medir); } }, { passive: true });
    window.addEventListener('resize', medir);
    medir();
  }

  /* 2 · el estante vivo de la portada: un libro se adelanta, el panel toma su color y el pie dice su libertad */
  var vit = d.querySelector('.vitrina'), pie = d.querySelector('.nivel');
  if (vit) {
    var libros = [].slice.call(vit.querySelectorAll('.libro3d')), i = -1, t = null, visible = true, manos = false;
    var pon = function (n) {
      i = (n + libros.length) % libros.length;
      libros.forEach(function (a, j) { a.classList.toggle('arriba', j === i); });
      var x = L[libros[i].getAttribute('data-libro')];
      if (!x) return;
      vit.style.setProperty('--fv', x[2]);
      if (pie) {
        pie.style.setProperty('--c', x[2]);
        pie.querySelector('b').textContent = x[0];
        pie.querySelector('span').textContent = x[1] + ' · ' + libros[i].getAttribute('aria-label');
      }
    };
    var anda = function () {
      clearInterval(t);
      if (!quieto && visible && !manos) t = setInterval(function () { pon(i + 1); }, 2800);
    };
    libros.forEach(function (a, j) {
      a.addEventListener('pointerenter', function () { manos = true; clearInterval(t); pon(j); });
      a.addEventListener('focus', function () { pon(j); });
    });
    vit.addEventListener('pointerleave', function () { manos = false; vit.style.transform = ''; anda(); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; anda(); }, { threshold: .2 }).observe(vit);
    pon(1);   /* empieza en el lago: los cimientos */
    requestAnimationFrame(function () { vit.classList.add('lista'); });
    anda();
    if (!quieto && window.matchMedia && matchMedia('(hover:hover) and (pointer:fine)').matches) {
      vit.addEventListener('pointermove', function (e) {
        var r = vit.getBoundingClientRect();
        vit.style.transform = 'perspective(1400px) rotateY(' + (((e.clientX - r.left) / r.width - .5) * 7).toFixed(2) + 'deg) rotateX(' + ((.5 - (e.clientY - r.top) / r.height) * 5).toFixed(2) + 'deg)';
      });
    }
  }

  /* 3 · la obra: se toca una capa y se abre su libro en la estantería */
  var o = d.querySelector('[data-obra]');
  if (o) {
    var caja = o.querySelector('.obra7-img'), ob = o.querySelector('.obra7-pie b'), os = o.querySelector('.obra7-pie span');
    var marca = function (k) {
      var x = L[k]; if (!x) return;
      o.style.setProperty('--my', (x[3] + x[4] / 2) + '%'); o.style.setProperty('--c', x[2]);
      ob.textContent = x[0]; os.textContent = x[1];
      caja.querySelectorAll('button').forEach(function (u) { u.setAttribute('aria-pressed', u.getAttribute('data-nivel') === k ? 'true' : 'false'); });
    };
    Object.keys(L).forEach(function (k) {
      var x = L[k], tab = d.getElementById('t-' + k), u = d.createElement('button');
      u.type = 'button'; u.setAttribute('data-nivel', k);
      u.setAttribute('aria-label', x[0] + ', ' + x[1] + ': ' + (tab ? tab.textContent.trim() : k));
      u.style.setProperty('--y', x[3] + '%'); u.style.setProperty('--h', x[4] + '%');
      u.addEventListener('click', function () { if (window.TCD_LIBRO) window.TCD_LIBRO(k, false); marca(k); });
      caja.appendChild(u);
    });
    var sel = d.querySelector('.tapas-sel');
    if (sel && 'MutationObserver' in window) new MutationObserver(function () {
      var a = sel.querySelector('[role=tab][aria-selected=true]'); if (a) marca(a.getAttribute('aria-controls'));
    }).observe(sel, { subtree: true, attributes: true, attributeFilter: ['aria-selected'] });
    var ya = sel && sel.querySelector('[role=tab][aria-selected=true]');
    marca(ya ? ya.getAttribute('aria-controls') : 'lago');
  }

  /* 4 · lo que llega al bajar, la estampa de la oferta y la tacha de la suma de los libros sueltos (el precio nunca se anima: siempre dice el precio) */
  var oferta = d.querySelector('.caja-oferta');
  if (!quieto && 'IntersectionObserver' in window) {
    d.documentElement.classList.add('org-js');
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add('visto'); io.unobserve(e.target);
      });
    }, { threshold: .15, rootMargin: '0px 0px -6% 0px' });
    d.querySelectorAll('.banda .cabeza, .obra7, .medallon, .cap-cab').forEach(function (x) { x.classList.add('org-entra'); io.observe(x); });
    if (oferta) io.observe(oferta);
  } else if (oferta) oferta.classList.add('visto');
})();
