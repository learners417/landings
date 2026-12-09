"""Páginas de preparación post-agenda (9 dic 2026): el formulario con el que Javo prepara el regalo.
   python3 preparar_regalo.py -> fijas/preparar-regalo-profesionales.html y fijas/preparar-regalo-centros.html (y las copia a site/).
   No guarda nada en la página: abre WhatsApp con las respuestas listas (igual que /centros-preparacion). Sin precios."""
import pathlib, html
ECO = pathlib.Path(__file__).parent
WA = '5492944217689'
LOGO = 'https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/organico/logo-chico.webp'
FOTO = 'https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/centros/v3/mate-lago-m.webp'
CSS = ('*{box-sizing:border-box;margin:0}body{background:#2B4E68;color:#FBF8F1;font:500 17px/1.5 Manrope,sans-serif;-webkit-font-smoothing:antialiased}'
 'main{max-width:560px;margin:0 auto;padding:22px 22px 80px;text-align:center}.m{display:flex;gap:10px;align-items:center;justify-content:center;font:800 13px Manrope,sans-serif;letter-spacing:.04em}.m img{width:30px;height:30px;border-radius:50%}'
 'h1{font:800 clamp(34px,9.4vw,52px)/1.05 Manrope,sans-serif;letter-spacing:-.03em;margin:26px 0 12px;text-wrap:balance}h1 u,h2 u{font:italic 500 1em Literata,serif;text-decoration:none;color:#E7C583}'
 '.it{font:italic 500 19px Literata,serif;color:#E7C583}p.s{max-width:34ch;margin:0 auto}'
 '.yo{width:96px;height:96px;border-radius:50%;object-fit:cover;object-position:50% 20%;border:3px solid #E7C583;margin:26px auto 0;display:block}'
 '.c{background:#F4EEE3;color:#1C3345;border-radius:22px;padding:24px 20px;margin-top:22px;text-align:left}.c h2{font:800 24px/1.1 Manrope,sans-serif;letter-spacing:-.02em}.c .n{font:800 13px Manrope,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#2B4E68;margin-bottom:6px}'
 '.c p{font-size:16px;color:#3A4A56;margin-top:6px}label{display:block;font:700 15px Manrope,sans-serif;margin-top:16px}input,select,textarea{width:100%;margin-top:6px;padding:13px 14px;border:1.5px solid #C9BFAE;border-radius:12px;font:500 16px Manrope,sans-serif;background:#fff;color:#1C3345}'
 'textarea{min-height:84px;resize:vertical}.b{display:block;width:100%;margin-top:22px;background:#E7C583;color:#1C3345;border:0;border-radius:99px;padding:18px;font:800 18px Manrope,sans-serif;text-align:center;text-decoration:none;cursor:pointer}'
 '.b.o{background:#2B4E68;color:#FBF8F1}.p{font-size:14px;color:#5A6872;text-align:center;margin-top:10px}.err{color:#9B2C1F;font-size:14px;margin-top:8px;min-height:18px}'
 'ol{list-style:none;padding:0;margin-top:14px;display:grid;gap:12px}li{display:flex;gap:12px;font:600 16px/1.35 Manrope,sans-serif;color:#1C3345}li b{flex:none;width:26px;height:26px;border-radius:50%;background:#2B4E68;color:#E7C583;display:grid;place-items:center;font-size:14px}'
 '@keyframes up{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}.c,h1{animation:up .6s both}@media(prefers-reduced-motion:reduce){.c,h1{animation:none}}')
def campos(lista):
    out = ''
    for k, lab, tipo, opc in lista:
        if tipo == 'select':
            out += '<label>%s<select name="%s" required><option value="">Elige una</option>%s</select></label>' % (lab, k, ''.join('<option>%s</option>' % html.escape(o) for o in opc))
        elif tipo == 'area':
            out += '<label>%s<textarea name="%s" required></textarea></label>' % (lab, k)
        else:
            out += '<label>%s<input name="%s" required></label>' % (lab, k)
    return out
PAGINAS = {
 'profesionales': dict(titulo='Tu regalo ya se está preparando', eyebrow='Llamada agendada', h1='Tu regalo <u>se prepara con esto.</u>', min='30',
   sub='Responde estas 7 preguntas (3 minutos). Con eso preparo tu oferta de enero y los mensajes para tus contactos, y te los entrego en la llamada.',
   wa='Hola Javo, agendé mi llamada de regalo. Mis respuestas:',
   campos=[('nombre','Tu nombre','t',()),('profesion','Tu profesión','t',()),
     ('semana','¿Cuántos consultantes atiendes por semana?','select',('Menos de 5','5 a 10','11 a 20','Más de 20')),
     ('cobro','¿Cómo cobras hoy?','select',('Por sesión suelta','Por paquete de sesiones','Ya vendo programas','Otra forma')),
     ('base','¿Cuántos contactos tienes en tu base o difusión?','select',('Menos de 100','100 a 500','501 a 1.000','Más de 1.000')),
     ('primero','¿A quién le ofrecerías primero tu programa de enero?','area',()),('lograr','¿Qué te gustaría lograr en enero?','area',())],
   pasos=['Confirmas por WhatsApp y me envías tus respuestas.','Preparo tu regalo con lo que me contaste. Si necesito algo más, te lo pregunto por WhatsApp.','Nos reunimos 30 minutos y te lo entrego.','Decides si seguimos trabajando juntos. Sin compromiso.']),
 'centros': dict(titulo='Tu regalo ya se está preparando', eyebrow='Llamada agendada', h1='El regalo de tu centro <u>se prepara con esto.</u>', min='20',
   sub='Responde estas 7 preguntas (3 minutos). Con eso preparo la suscripción mensual de tu centro y los mensajes para tus contactos, y te los entrego en la llamada.',
   wa='Hola Javo, agendé la llamada de regalo para mi centro. Mis respuestas:',
   campos=[('nombre','Tu nombre y el nombre de tu centro','t',()),('tipo','¿Qué tipo de centro es?','select',('Salud mental','Salud física','Salud integral','Bienestar','Otro')),
     ('equipo','¿Cuántos profesionales atienden?','select',('2 a 4','5 a 9','10 a 20','Más de 20')),
     ('decide','¿Quién decide?','select',('Yo decido','Decidimos entre socios','Decide otra persona')),
     ('base','¿Cuántos contactos tiene la base del centro?','select',('Menos de 200','200 a 1.000','1.001 a 5.000','Más de 5.000')),
     ('programa','¿Qué grupo o programa mensual crees que le serviría a tu centro?','area',()),('lograr','¿Qué te gustaría lograr con tu centro en enero?','area',())],
   pasos=['Confirmas por WhatsApp y me envías tus respuestas.','Preparo tu regalo con lo que me contaste. Si necesito algo más, te lo pregunto por WhatsApp.','Nos reunimos 20 minutos y te lo entrego.','Decides si seguimos trabajando juntos. Sin compromiso.']),
}
JS = ('(function(){var f=document.getElementById("f"),e=document.getElementById("e");f.addEventListener("submit",function(ev){ev.preventDefault();var d=new FormData(f),l=[];'
 'd.forEach(function(v,k){l.push("• "+f.querySelector("[name="+k+"]").closest("label").firstChild.textContent+" "+v)});'
 'var t=document.getElementById("wa").value+"\\n"+l.join("\\n");location.href="https://wa.me/' + WA + '?text="+encodeURIComponent(t)})})();')
for k, o in PAGINAS.items():
    pasos = ''.join('<li><b>%d</b><span>%s</span></li>' % (i + 1, p) for i, p in enumerate(o['pasos']))
    wa = o['wa']
    s = ('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">'
      '<title>%s · Tu Clínica Digital</title><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
      '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&family=Literata:ital,wght@1,500&display=swap"><style>%s</style></head><body><main>'
      '<p class="m"><img src="%s" alt="" width="30" height="30">Tu Clínica Digital</p><img class="yo" src="%s" alt="Javo Katz" width="96" height="96">'
      '<p class="it" style="margin-top:14px">%s · %s minutos conmigo</p><h1>%s</h1><p class="s">%s</p>'
      '<form id="f" class="c"><p class="n">Paso único · 3 minutos</p><h2>Cuéntame de ti</h2><p>Solo uso esto para preparar tu regalo.</p>%s'
      '<input type="hidden" id="wa" value="%s"><button class="b" type="submit">Enviarme mis respuestas por WhatsApp</button><p class="p">Se abre WhatsApp con tus respuestas listas. No se guarda nada en esta página.</p></form>'
      '<section class="c"><p class="n">Lo que viene</p><ol>%s</ol></section></main><script>%s</script></body></html>') % (
      o['titulo'], CSS, LOGO, FOTO, o['eyebrow'], o['min'], o['h1'], o['sub'], campos(o['campos']), html.escape(wa), pasos, JS)
    (ECO / 'fijas' / ('preparar-regalo-%s.html' % k)).write_text(s, encoding='utf-8')
    (ECO / 'site' / ('preparar-regalo-%s.html' % k)).write_text(s, encoding='utf-8')
    print(k, len(s))
