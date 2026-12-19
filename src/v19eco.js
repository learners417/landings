/* Piel v19 para el resto del ecosistema (19 dic 2026). Tres cosas, sin tocar el contenido:
   1. En cada h1 y h2 la última parte queda sobre la caja dorada: lo que la página ya marcaba en cursiva (em, i),
      o si no marca nada, desde la última coma o punto, o la última mitad de las palabras.
   2. Los fondos claros de las bandas pasan a papel crema con grano; las tarjetas blancas quedan blancas.
   3. Los fondos oscuros llevan el grano encima de su color. */
(function () {
  var d = document, b = d.body;
  if (!b || !b.classList.contains('v19e')) return;
  function palabras(t) { return (t.match(/\S+/g) || []).length; }
  function caja(h) {
    if (h.querySelector('.caja') || h.closest('form,dialog,[data-sin-caja]')) return;
    var marca = h.querySelectorAll('em, i');
    if (marca.length) { var u = marca[marca.length - 1]; if (!u.children.length) u.classList.add('caja'); return; }   /* una cursiva armada por dentro (letras animadas) queda como está */
    var total = palabras(h.textContent);
    if (total < 3) return;
    var txt = h.textContent.replace(/\s+$/, ''), corte = -1, m, re = /[,.:;?!»]\s+(?=\S)/g;
    while ((m = re.exec(txt))) corte = m.index + m[0].length;
    var quiero = corte > 0 ? palabras(txt.slice(corte)) : Math.max(2, Math.floor(total / 2));
    if (quiero >= total || quiero < 1) quiero = Math.max(2, Math.floor(total / 2));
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
  d.querySelectorAll('h1, h2').forEach(caja);
  function luz(c) {
    var m = c.match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?/);
    if (!m || (m[4] !== undefined && +m[4] < .5)) return -1;
    return (0.2126 * m[1] + 0.7152 * m[2] + 0.0722 * m[3]) / 255;
  }
  d.querySelectorAll('body, header, section, footer, main, body > div, .hero, [class*=banda]').forEach(function (e) {
    var cs = getComputedStyle(e), l = luz(cs.backgroundColor);
    if (cs.backgroundImage !== 'none') return;   /* fotos y degradés: quedan como están */
    if (l > .8 && l < .985) e.classList.add('papel19');
    else if (l >= 0 && l < .25) e.classList.add('grano19');
  });
})();
