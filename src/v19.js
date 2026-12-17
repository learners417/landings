/* Piel v19 (17 dic 2026): la frase que da la vuelta sobre caja dorada, como en los carruseles y las tapas.
   En cada título grande (h1 y h2) la última parte queda sobre la caja. Si el título ya trae líneas (.l),
   la caja va en la última línea; si no, en la última mitad de las palabras (desde una coma o un punto si los hay). */
(function () {
  var d = document, b = d.body;
  if (!b || !b.classList.contains('v19')) return;
  var FUERA = '.ficha,.peli,.tarjeta-oferta,.lector,.hoja:not(.inicio):not(.fin),.modal,dialog,[data-sin-caja]';
  function palabras(t) { return (t.match(/\S+/g) || []).length; }
  function caja(h) {
    if (h.querySelector('.caja') || h.closest(FUERA)) return;
    var ls = h.querySelectorAll(':scope > .l');
    if (ls.length > 1) { ls[ls.length - 1].classList.add('caja'); return; }
    var total = palabras(h.textContent);
    if (total < 3) return;
    /* desde dónde: la última coma, punto o dos puntos que no esté al final; si no, la mitad de las palabras */
    var txt = h.textContent.replace(/\s+$/, ''), corte = -1, m, re = /[,.:;?!»]\s+(?=\S)/g;
    while ((m = re.exec(txt))) corte = m.index + m[0].length;
    var quiero = corte > 0 ? palabras(txt.slice(corte)) : Math.max(2, Math.floor(total / 2));
    if (quiero >= total || quiero < 1) quiero = Math.max(2, Math.floor(total / 2));
    /* recorre los textos desde el final hasta juntar esas palabras */
    var w = d.createTreeWalker(h, NodeFilter.SHOW_TEXT), nodos = [], n;
    while ((n = w.nextNode())) nodos.push(n);
    var cuenta = 0, nodo = null, off = 0;
    for (var i = nodos.length - 1; i >= 0 && !nodo; i--) {
      var s = nodos[i].nodeValue, re2 = /\S+/g, pos = [], mm;
      while ((mm = re2.exec(s))) pos.push(mm.index);
      for (var j = pos.length - 1; j >= 0; j--) { cuenta++; if (cuenta === quiero) { nodo = nodos[i]; off = pos[j]; break; } }
    }
    if (!nodo) return;
    var r = d.createRange(); r.setStart(nodo, off); r.setEndAfter(h.lastChild);
    var sp = d.createElement('span'); sp.className = 'caja';
    sp.appendChild(r.extractContents()); h.appendChild(d.createTextNode(' ')); h.appendChild(sp);
  }
  d.querySelectorAll('h1, h2, .h1, .h2').forEach(caja);
  /* los bloques oscuros toman, en orden, los colores de los lomos */
  var lomos = ['lomo-montana', 'lomo-rio', 'lomo-bosque', 'lomo-lago'], k = 0;
  d.querySelectorAll('section.oscuro, section.noche, .banda.oscuro, .banda.noche').forEach(function (s) {
    if (s.matches('.cierre')) return;   /* el cierre queda de noche, como el final de un libro */
    s.classList.add(lomos[k++ % lomos.length]);
  });
})();

/* el video de ventas (VSL): del repo, de la rama que se está mirando; jsDelivr y, si falla, GitHub */
(function (d) {
  var rama = (window.__tcdCarga || {}).rama || 'main';
  d.querySelectorAll('video[data-vsl]').forEach(function (v) {
    var p = v.getAttribute('data-vsl'), q = v.getAttribute('data-poster');
    if (q) v.poster = 'https://cdn.jsdelivr.net/gh/learners417/landings@' + rama + '/' + q;
    v.src = 'https://cdn.jsdelivr.net/gh/learners417/landings@' + rama + '/' + p;
    v.addEventListener('error', function () { if (v.src.indexOf('raw.githubusercontent') < 0) { v.src = 'https://raw.githubusercontent.com/learners417/landings/' + rama + '/' + p; if (q) v.poster = 'https://raw.githubusercontent.com/learners417/landings/' + rama + '/' + q; } }, { once: true });
  });
})(document);
