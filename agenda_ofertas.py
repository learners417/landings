"""Arma las dos páginas cortas de agenda de diciembre 2026 a partir de fijas/diagnostico.html.
   python3 agenda_ofertas.py  ->  fijas/enero-cobrado.html y fijas/programa-de-tu-centro.html
   Después: python3 publicar.py (las copia a site/). Sin precios ni cupos: se dicen en la llamada."""
import re, pathlib
ECO = pathlib.Path(__file__).parent
BASE = (ECO / 'fijas' / 'diagnostico.html').read_text(encoding='utf-8')


CSS = (
 '.nh{padding:16px 22px 30px;text-align:left}.nh>*{max-width:640px;margin-left:auto;margin-right:auto}'
 '.n-marca{font:800 12px Manrope,sans-serif;letter-spacing:.18em;text-transform:uppercase;opacity:.65;margin-bottom:22px}'
 '.n-para{font:700 14px/1.3 Manrope,sans-serif;margin-bottom:12px}'
 '.nh h1{font-size:clamp(38px,11vw,62px);line-height:1.02;letter-spacing:-.03em;text-wrap:balance;margin-bottom:14px}'
 '.n-sub{font-size:19px;line-height:1.4;margin-bottom:22px}'
 '.nh .btn{max-width:640px;font-size:19px;padding:18px}.n-micro{font-size:14px;line-height:1.4;margin-top:12px;text-align:center;opacity:.8}'
 '.ns{padding:40px 22px}.ns>*{max-width:640px;margin-left:auto;margin-right:auto}'
 '.ns h2{text-align:left;font-size:clamp(27px,7.4vw,38px);margin-bottom:18px}'
 '.ns .btn{margin-top:22px;max-width:640px}'
 '.n-pie{font-size:18px;line-height:1.4;margin-top:18px;font-weight:700}'
 '.llamada{padding:20px 20px 16px;border-radius:16px;text-align:left}'
 '.ll-t{margin:0 0 12px;font-size:13px;letter-spacing:.08em;text-transform:uppercase;font-weight:800}'
 '.llamada ol{list-style:none;margin:0;padding:0;display:grid;gap:12px}.llamada li{display:flex;gap:12px;align-items:flex-start;font-size:17px;line-height:1.4}'
 '.llamada li b{flex:none;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;font-size:15px}'
 '.ll-f{display:flex;gap:12px;align-items:center;margin-top:16px;padding-top:14px;border-top:1px solid #0002}'
 '.ll-f img{width:56px;height:56px;border-radius:50%;object-fit:cover;object-position:50% 25%;flex:none}'
 '.ll-f p{margin:0;font-size:14px;line-height:1.35}.ll-f strong{display:block;font-size:15px}'
 '.nh .n-marca{margin-bottom:22px}.nh .n-para{margin-bottom:10px}.nh .n-sub{margin-bottom:22px}.nh .n-micro{margin-top:12px}'
 '@media(min-width:700px){.nh{padding:28px 22px 56px}.ns{padding:64px 22px}}'
)

CSS2 = (
 '.prueba{padding:0 22px 34px}.prueba figure{max-width:640px;margin:0 auto;display:flex;gap:14px;align-items:center;background:#fff;border-radius:14px;padding:14px;box-shadow:0 10px 30px -18px #0006}'
 '.prueba img{width:64px;height:64px;border-radius:50%;object-fit:cover;flex:none}.prueba blockquote{font-size:16px;line-height:1.35;color:#2B2724;font-weight:700}'
 '.prueba figcaption{font-size:13px;color:#5A534A;margin-top:4px;font-weight:600}'
 '.queda ol{list-style:none;padding:0;counter-reset:q;display:grid;gap:10px}.queda li{counter-increment:q;position:relative;padding-left:40px;font-size:17px;line-height:1.35}'
 '.queda li:before{content:counter(q);position:absolute;left:0;top:0;width:28px;height:28px;border-radius:50%;background:var(--ac);color:#fff;font:800 14px Manrope,sans-serif;display:grid;place-items:center}'
 '.queda li b{display:block}.aviso{background:var(--ac);color:#fff}.aviso h2{color:#fff}.aviso p{font-size:19px;line-height:1.4;color:#fff}'
 '.gar{background:#2B2724;color:#F4EEE3}.gar h2{color:#F4EEE3}.gar ul{list-style:none;padding:0;display:grid;gap:12px}'
 '.gar li{border:1px solid #E7C58355;border-radius:12px;padding:16px;font-size:17px;line-height:1.4}.gar li b{display:block;color:#E7C583;margin-bottom:4px}'
 '.gar .n-pie{color:#F4EEE3;font-weight:600;font-size:15px;opacity:.8}'
 '.ahora ul{list-style:none;padding:0;display:grid;gap:0}.ahora li{display:flex;gap:14px;padding:12px 0;border-bottom:1px solid #DCD2C1;font-size:17px;line-height:1.35}'
 '.ahora li b{flex:none;width:86px;color:var(--ac);font-weight:800}'
 '.quien{padding-top:0}.quien p{font-size:17px;line-height:1.45}'
)
QUIEN = ('<section class="ns quien-soy"><h2>Quién soy</h2><p>Soy Javo Katz. Hace más de 6 años trabajo con profesionales de la salud y escribí 8 libros para ellos. '
 'Vivo en Bariloche y trabajo solo: lo que ves aquí lo armo yo.</p></section>')
PRUEBA_B2C = ('<div class="prueba enero"><figure><img src="https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/casos/6abc83aa6c64b8e488a2f025-ani.webp" alt="" loading="lazy" decoding="async">'
 '<div><blockquote>«Llevo ya varias llamadas donde nadie me pide rebaja. Antes me pedían todo el tiempo.»</blockquote><figcaption>Ani Martínez · trabajó conmigo</figcaption></div></figure></div>')
MAS_B2C = ('<section class="ns aviso"><h2>No necesitas seguidores ni anuncios</h2><p>Se lo ofreces a quienes ya confían en ti: tus pacientes de ahora y los que atendiste antes. Con unas 30 personas en tu WhatsApp alcanza.</p></section>'
 '<section class="ns queda"><h2>Todo lo que queda hecho</h2><ol>'
 '<li><b>Tu programa de 8 a 12 semanas</b>Nombre, contenido semana por semana y precio.</li>'
 '<li><b>Tu página con botón de pago</b>La escribo y la publico yo el miércoles 16.</li>'
 '<li><b>Tu lista ordenada</b>A quién escribirle primero.</li>'
 '<li><b>Los mensajes de diciembre</b>Escritos para tu lista, del 17 al 23.</li>'
 '<li><b>Tu primer envío, en vivo</b>El jueves 17 envías conmigo al lado y te redacto cada respuesta.</li>'
 '<li><b>Los mensajes de enero</b>Programados antes de las fiestas.</li>'
 '<li><b>Tu propia app</b>Con tu nombre y tu programa, para tus pacientes.</li>'
 '<li><b>Mi WhatsApp directo</b>Hasta el 23 de diciembre.</li></ol>'
 '<p class="n-pie">Si entras antes del jueves 10, sumas una sesión 1 a 1 conmigo el 7 de enero.</p></section>'
 '<section class="ns gar"><h2>La garantía, por escrito</h2><ul>'
 '<li><b>De entrega</b>El jueves 17 tienes tu programa, tu página y tus mensajes listos. Si falta algo, sigo hasta que esté.</li>'
 '<li><b>De recuperación</b>Si hiciste los dos días y le escribiste al menos a 30 personas de tu lista, sigo contigo cada semana, sin costo, hasta que recuperes lo que pagaste.</li></ul>'
 '<p class="n-pie">No hay devolución de dinero. El riesgo lo cargo yo, con trabajo.</p></section>'
 '<section class="ns ahora"><h2>Por qué ahora</h2><ul>'
 '<li><b>Martes 15</b><span>Cierra la agenda de llamadas.</span></li>'
 '<li><b>16 y 17</b><span>Los dos días de trabajo. Es lo último que hago este año.</span></li>'
 '<li><b>Viernes 18</b><span>Me tomo unos días. No abro nada más hasta enero.</span></li>'
 '<li><b>Fiestas</b><span>Tus pacientes deciden con qué empiezan el año.</span></li></ul>'
 '<a class="btn" href="#agenda" data-cta="ahora">Elegir mi horario</a></section>')
MAS_B2B = ('<section class="ns aviso"><h2>Para quién es el programa</h2><p>Para las personas que hoy esperan turno en tu centro y para las que terminaron su plan y se fueron. Es un grupo online, con cuota mensual, que el centro cobra directo.</p></section>'
 '<section class="ns queda"><h2>Todo lo que queda hecho</h2><ol>'
 '<li><b>El programa grupal</b>Escrito con el profesional que lo va a dar.</li>'
 '<li><b>La página con inscripción</b>Con cobro mensual automático en la cuenta del centro.</li>'
 '<li><b>La app con la marca del centro</b>Encuentros, materiales y avisos.</li>'
 '<li><b>Los mensajes de invitación</b>Para quienes esperan turno, los pacientes actuales y los que terminaron.</li>'
 '<li><b>El guion de la recepción</b>Qué decir en el mostrador y por WhatsApp, con una práctica de 30 minutos conmigo.</li>'
 '<li><b>La publicación para redes</b>Lista para el día que abren.</li>'
 '<li><b>El lanzamiento en vivo</b>Ese día estoy 2 horas con la recepción, respondiendo consultas.</li>'
 '<li><b>El informe del primer mes</b>Cuántos se anotaron y qué se ajusta.</li></ol><p class="n-pie">Lo armo yo, en 3 días. De tu equipo hace falta una hora por semana de un profesional.</p></section>'
 '<section class="ns gar"><h2>El riesgo lo cargo yo</h2><ul>'
 '<li><b>La mitad, contra entrega</b>La segunda mitad se paga cuando ya está todo hecho y lo vieron.</li>'
 '<li><b>10 inscriptos o sigo</b>Si al 31 de marzo el programa no tiene 10 personas inscriptas, sigo con mensajes y difusión, sin costo, hasta llegar.</li>'
 '<li><b>Gano si el centro gana</b>Después cobro solo una parte de lo que el programa cobra. Si no cobra, no se paga.</li></ul></section>'
 '<section class="ns ahora"><h2>Por qué ahora</h2><ul>'
 '<li><b>Hasta el 14</b><span>Quien empieza hasta el lunes 14 lo tiene listo antes del 18.</span></li>'
 '<li><b>Jueves 17</b><span>Cierra. Lo que entra el 15, 16 o 17 se entrega la semana del 5 de enero.</span></li>'
 '<li><b>Enero</b><span>Los turnos bajan. Es el mes para tener una cuota entrando.</span></li></ul>'
 '<a class="btn" href="#agenda" data-cta="ahora">Elegir horario</a></section>')

def cambia(s, viejo, nuevo, veces=1):
    assert s.count(viejo) >= 1, 'no encontré: ' + viejo[:60]
    return s.replace(viejo, nuevo) if veces == 0 else s.replace(viejo, nuevo, veces)

def entre(s, desde, hasta, nuevo):
    a = s.index(desde); b = s.index(hasta, a) + len(hasta)
    return s[:a] + nuevo + s[b:]

def arma(o):
    s = BASE
    desc = o['desc']
    s = cambia(s, '<title>Tu Clínica Digital · Javo Katz</title>', '<title>%s · Tu Clínica Digital</title>' % o['titulo'])
    s = cambia(s, 'content="Tu Clínica Digital · Javo Katz"', 'content="%s · Tu Clínica Digital"' % o['titulo'])
    s = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*(")', lambda m: m.group(1) + desc + m.group(2), s)
    s = cambia(s, "content_name:'vsl-diagnostico'", "content_name:'agenda-%s'" % o['ruta'])
    s = cambia(s, "{pagina:'diagnostico'}", "{pagina:'%s'}" % o['ruta'])
    s = cambia(s, 'desde=diagnostico', 'desde=' + o['ruta'], 0)
    # primera pantalla
    # arriba: cada oferta tiene su propia piel (o['hero'], o['css']); pensado primero para celular y tráfico frío.
    pasos = ''.join('<li><b>%d</b><span>%s</span></li>' % (i + 1, t) for i, t in enumerate(o['pasos']))
    llamada = ('<section class="ns ns-ll"><div class="llamada"><p class="ll-t">%s</p><ol>%s</ol>'
        '<div class="ll-f"><img src="https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/vsl/portada-a-m169.webp" alt="Javo Katz" width="56" height="56" loading="lazy" decoding="async">'
        '<p><strong>Javo, de Tu Clínica Digital</strong>La llamada es conmigo, no con un vendedor.</p></div></div>'
        '<a class="btn" href="#agenda" data-cta="llamada">%s</a></section>' % (o['pasos_t'], pasos, o['boton']))
    s = entre(s, '<header class="hero">', '</header>',
        o['hero'].replace('</header>', '</header>' + o.get('prueba', ''), 1) + o.get('mas', '') + ('' if o.get('corta') else llamada) + QUIEN + '<div id="vsl" style="display:none"><button type="button" id="vsl-son" hidden></button></div>')
    s = cambia(s, '</head>', FUENTE4 + '<style>' + CSS + CSS2 + o['css'] + '</style>\n</head>')
    s = cambia(s, '>Agendar mi diagnóstico sin costo</a>', '>%s</a>' % o['boton'], 0)
    # agenda
    s = entre(s, '<div class="ag-cab"><h2>Elige tu horario</h2>', '</div><div class="ag-cal">',
        '<div class="ag-cab"><h2>Elige tu horario</h2>\n  <p class="suba">%s</p>\n  <p class="sub">%s<br><strong>Toca un día para ver las horas.</strong></p>\n  </div><div class="ag-cal">' % (o['fecha'], o['sub']))
    s = cambia(s, 'title="Calendario para agendar tu diagnóstico"', 'title="Calendario para agendar tu llamada"')
    s = cambia(s, 'FWSjxWxwv7BOYkd40xLA', o['cal'], 0)
    # casos
    s = entre(s, '<h2 class="rv">Algunos <em>casos de éxito.</em></h2>', '</h2>', '<h2 class="rv">%s</h2>' % o['casos'])
    # preguntas
    faq = ''.join('<details><summary>%s</summary><p>%s</p></details>\n  ' % p for p in o['faq'])
    s = entre(s, '<h2 style="margin-bottom:14px">Antes de agendar</h2>', '<p class="wa-p">¿Te quedó otra duda?',
        '<h2 style="margin-bottom:14px">Antes de agendar</h2>\n  ' + faq + '<p class="wa-p">¿Te quedó otra duda?')
    # cierre
    s = entre(s, '<div class="w final"><h2 class="rv">', '</h2>', '<div class="w final"><h2 class="rv">%s</h2>' % o['cierre'])
    s = entre(s, '<p class="suba">El 1 de enero suben los precios.', '</p>', '<p class="suba">%s</p>' % o['fecha'])
    s = entre(s, '<p>Programa de formación y mentoría en negocios', '</p>', '<p>%s La inversión se informa en la llamada, antes de cualquier pago.</p>' % o['legal'])
    s = entre(s, '<p>Reembolsos:', '</p>', '<p>Reembolsos: No ofrecemos reembolsos. La garantía es de acompañamiento y se explica en la llamada.</p>')
    s = cambia(s, 'las cifras que aparecen son casos reales de clientes, no un promedio ni una promesa.', 'los testimonios son casos reales de clientes, no un promedio ni una promesa.')
    s = entre(s, '<p><b>Tu Clínica Digital</b> es operada por', '</p>', '')
    s = entre(s, '<p>Contacto:', '</p>', '')
    for cual in ('Testimonio c342', 'Testimonio b065'):   # Esmeralda (pedido de TCD) y la portada «+10K en 90 días» (cifra sin respaldo): al final
        m = re.search(r'<button type="button" class="t"[^>]*data-nombre="%s".*?</button>' % cual, s, flags=re.S)
        assert m, 'no encontré ' + cual
        s = s.replace(m.group(0), '', 1); g = s.index('id="grilla"'); fin = s.index('</div>', g)
        s = s[:fin] + m.group(0) + s[fin:]
    # 8 dic, pedido de TCD: sin precios en público. La pregunta 4 del formulario filtra sin mostrar cifras.
    s = entre(s, '<fieldset class="q" data-q="4">', '</fieldset>',
        '<fieldset class="q" data-q="4"><legend><span>4/5</span>¿Puedes invertir en tu consulta este mes? <small style="display:block;margin-top:4px;font-weight:600;font-size:14px;color:#5A534A">(El monto te lo digo en la llamada. Si hoy no puedes invertir, te llevo a mis recursos gratuitos.)</small></legend><div class="op col">'
        '<label><input type="radio" name="inversion" value="Sí, puedo invertir este mes" required><b>Sí, puedo invertir este mes</b></label>'
        '<label><input type="radio" name="inversion" value="Depende de lo que vea en la llamada" required><b>Depende de lo que vea en la llamada</b></label>'
        '<label><input type="radio" name="inversion" value="Hoy no puedo invertir" data-fuera="herramientas" required><b>Hoy no puedo invertir</b></label></div>'
        '<p class="q-fuera" id="ws-fuera" hidden><b>Con esta respuesta, la llamada queda cerrada para ti por ahora.</b> Tu paso de hoy es este:</p></fieldset>')
    s = cambia(s, "'Ver programas de menos de 750'", "'Ver mis libros y mi app'")
    s = cambia(s, "«NO puedo invertir» y «Menos de 750» no abren WhatsApp", "«Hoy no puedo invertir» no abre WhatsApp")
    if o.get('sin_wa'):   # el formulario de WhatsApp pregunta por la profesión: no aplica a un centro
        s = cambia(s, '</head>', '<style>.wa-p,.waf,.waf-msg{display:none!important}</style>\n</head>')
    (ECO / 'fijas' / (o['ruta'] + '.html')).write_text(s, encoding='utf-8')
    print(o['ruta'], len(s))

HERO_B2C = '<header class="hero nh enero">\n  <p class="n-marca">Tu Clínica Digital · Javo Katz</p>\n  <p class="n-para" id="bajada">Si atiendes 1 a 1 y cobras por sesión:</p>\n  <h1 id="titular">Empieza enero con pacientes <em>que ya pagaron.</em></h1>\n  <p class="n-sub">En dos días armo contigo tu programa y el mensaje para ofrecérselo a tus pacientes de siempre.</p>\n  <a class="btn" href="#agenda" data-cta="arriba">Elegir mi horario</a>\n  <p class="n-micro">Llamada de 30 minutos conmigo · Sin costo · Hasta el martes 15</p>\n  <div class="almanaque" aria-hidden="true"><p>Enero</p><div><i></i><i></i><i></i><i></i><i>1</i><i>2</i><i>3</i><i>4</i><i class="ok">5</i><i>6</i><i class="ok">7</i><i>8</i><i>9</i><i>10</i><i>11</i><i class="ok">12</i><i>13</i><i class="ok">14</i><i>15</i><i>16</i><i>17</i><i>18</i><i class="ok">19</i><i>20</i><i class="ok">21</i><i>22</i><i>23</i><i>24</i><i>25</i><i class="ok">26</i><i>27</i><i class="ok">28</i><i>29</i><i>30</i><i>31</i></div></div>\n</header>\n<section class="ns suena"><h2>¿Te suena?</h2>\n  <ul><li><b>Te enfermas</b> y esa semana no cobras.</li><li><b>Te cancelan</b> a último momento y esa hora se pierde.</li><li><b>Diciembre se vacía</b> y enero arranca de cero.</li><li><b>Para ganar más</b> solo te queda atender más horas.</li></ul>\n  <p class="n-pie">Todo eso viene de lo mismo: cobras sesión por sesión.</p>\n</section>\n<section class="ns dias"><h2>Lo que hacemos <em>en dos días</em></h2>\n  <ol><li><span>Miércoles 16</span><p><b>Armamos tu programa.</b> Qué incluye, cuánto dura y cuánto cuesta. Queda tu página con el cobro publicada.</p></li>\n  <li><span>Jueves 17</span><p><b>Escribimos tus mensajes</b> y los envías ese mismo día a tus pacientes de siempre.</p></li>\n  <li><span>Enero</span><p><b>Empiezas el año con lugares ya pagados,</b> antes de abrir la agenda.</p></li></ol>\n  <p class="n-pie">Lo hago contigo, en vivo. No te llevas tareas.</p>\n</section>'
CSS_B2C = ':root{--ac:#904932}.enero{background:var(--papel);color:var(--tinta)}.prueba.enero{color:inherit}.enero p{color:var(--tinta)}.enero .n-micro{color:#5A534A;opacity:1}.enero .almanaque p{color:#fff}.enero .n-para{color:#904932}.enero h1{font-family:Literata,serif;font-weight:600}.enero h1 em{color:#904932}.enero .btn,.ns .btn{background:#904932;color:#fff;border-radius:14px}.almanaque{margin-top:30px;background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 18px 40px -18px #2B272466;rotate:-1.5deg;max-width:340px!important}.almanaque p{background:#904932;color:#fff;font:italic 600 22px Literata,serif;padding:8px 16px}.almanaque div{display:grid;grid-template-columns:repeat(7,1fr);gap:14px 4px;padding:12px 12px 18px}.almanaque i{font:700 13px Manrope,sans-serif;font-style:normal;aspect-ratio:1;display:grid;place-items:center;color:#5A534A;border-radius:50%}.almanaque i.ok{background:#2C4A38;color:#fff;position:relative}.almanaque i.ok:after{content:"pagado";position:absolute;bottom:-7px;font:800 7px Manrope,sans-serif;letter-spacing:.04em;background:#E7C583;color:#2B2724;padding:1px 3px;border-radius:3px;text-transform:uppercase}.suena{background:#fff}.suena ul{list-style:none;padding:0;display:grid;gap:10px}.suena li{background:var(--papel);border-left:4px solid #904932;border-radius:10px;padding:14px 16px;font-size:18px;line-height:1.35}.ns h2{font-family:Literata,serif;font-weight:600}.ns h2 em{color:#904932}.dias ol{list-style:none;padding:0;display:grid;gap:0;border-left:2px solid #904932;margin-left:6px!important}.dias li{padding:0 0 22px 20px;position:relative}.dias li:before{content:"";position:absolute;left:-8px;top:4px;width:14px;height:14px;border-radius:50%;background:#904932}.dias li span{font:800 13px Manrope,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#904932}.dias li p{font-size:18px;line-height:1.4;margin-top:4px}.ns-ll{background:#fff}.llamada{background:var(--papel)}.ll-t{color:#904932}.llamada li b{background:#904932;color:#fff}.casos h2 em,.cierre h2 em{font-family:Literata,serif}'
HERO_B2B = '<header class="hero nh centro">\n  <p class="n-marca">Tu Clínica Digital · Javo Katz</p>\n  <p class="n-para" id="bajada">Para quien dirige un centro de salud o bienestar</p>\n  <h1 id="titular">Un ingreso mensual para tu centro <em>que no depende de los turnos.</em></h1>\n  <p class="n-sub">Armo el programa de tu centro en 3 días. Tu equipo no prepara nada.</p>\n  <a class="btn" href="#agenda" data-cta="arriba">Elegir horario</a>\n  <p class="n-micro">Llamada de 20 minutos · Sin costo · Hasta el miércoles 16</p>\n  <div class="barras" aria-hidden="true"><span class="b-e">Hoy</span><span class="b-f"><span class="b-t">Turnos</span></span><span class="b-e">Con el programa</span><span class="b-f"><span class="b-t">Turnos</span><span class="b-c">Cuota mensual</span></span></div>\n</header>\n<section class="ns hoy"><h2>Hoy tu centro cobra así</h2>\n  <ul><li><b>1</b><span>Cada ingreso entra por un turno.</span></li><li><b>2</b><span>Si un profesional falta o se va, ese ingreso se cae.</span></li><li><b>3</b><span>En enero y febrero los turnos bajan y los gastos siguen igual.</span></li></ul>\n</section>\n'
CSS_B2B = ':root{--noche:#12281F;--terra:#2C4A38;--ac:#2C4A38}.centro{background:linear-gradient(170deg,#1D3F31,#12281F 70%);color:#F4EEE3}.centro .n-para{color:#E7C583;text-transform:uppercase;letter-spacing:.06em;font-size:12px;font-weight:800}.centro h1{font-weight:800;font-size:clamp(34px,9.6vw,58px)}.centro h1 em{font-style:normal;color:#E7C583}.centro .btn,.cierre .btn{background:#E7C583;color:#12281F;border-radius:8px}.ns .btn,.fija{border-radius:8px}.barras{margin-top:28px;display:grid;gap:6px}.b-e{font:800 12px Manrope,sans-serif;letter-spacing:.1em;text-transform:uppercase;opacity:.75;margin-top:8px}.b-f{display:flex;gap:4px}.b-t,.b-c{font:800 14px Manrope,sans-serif;padding:13px 12px;border-radius:6px}.b-t{background:#ffffff1f;flex:0 0 56%}.b-c{background:#E7C583;color:#12281F;flex:1}.centro h1,.centro h1 em{font-family:Manrope,sans-serif}.centro h1 em{font-weight:800}.centro p{color:#F4EEE3}.casos h2,.cierre h2{position:relative;z-index:3}.hoy{background:#fff}.hoy ul,.armado ul{list-style:none;padding:0;display:grid;gap:12px}.hoy li{display:flex;gap:14px;align-items:flex-start;font-size:18px;line-height:1.35;padding-bottom:12px;border-bottom:1px solid #DCD2C1}.hoy li b{font:800 26px Manrope,sans-serif;color:#2C4A38;line-height:1;width:22px;flex:none}.armado li{position:relative;padding:14px 14px 14px 46px;background:#fff;border-radius:8px;font-size:18px;line-height:1.35}.armado li:before{content:"✓";position:absolute;left:14px;top:13px;width:22px;height:22px;border-radius:50%;background:#2C4A38;color:#fff;font:800 13px Manrope,sans-serif;display:grid;place-items:center}.ns-ll{background:#12281F}.llamada{background:#ffffff12;color:#F4EEE3;border:1px solid #E7C58355}.ll-t{color:#E7C583}.llamada li b{background:#E7C583;color:#12281F}.ll-f{border-top-color:#E7C58333}.ns-ll .btn{background:#E7C583;color:#12281F}.casos h2 em,.cierre h2 em,.agenda h2 em{font-style:normal}'

# --- 8 dic, pedido de TCD: menos texto, más aire, oferta y entregables claros; centros explicado con ejemplos ---
HERO_B2C = HERO_B2C.split('</header>')[0] + '</header>' + (
 '<section class="ns suena"><h2>¿Te suena?</h2>'
 '<ul><li><b>Te enfermas</b> y esa semana no cobras.</li><li><b>Te cancelan</b> y esa hora se pierde.</li><li><b>Diciembre se vacía</b> y enero arranca de cero.</li></ul></section>'
 '<section class="ns quees"><p class="n-et">Qué es Enero cobrado</p><h2>Dos días conmigo. Te vas con tu programa <em>armado y ofrecido.</em></h2>'
 '<ol class="dias"><li><span>Miércoles 16</span><p>Armamos tu programa y publico tu página con el cobro.</p></li>'
 '<li><span>Jueves 17</span><p>Escribimos tus mensajes y los envías a tus pacientes.</p></li>'
 '<li><span>Enero</span><p>Empiezas con lugares ya pagados.</p></li></ol></section>')
MAS_B2C = ('<section class="ns queda"><h2>Lo que te llevas</h2><ol>'
 '<li><b>Tu programa</b>Con nombre, semanas y precio.</li>'
 '<li><b>Tu página con botón de pago</b>La publico yo.</li>'
 '<li><b>Tus mensajes</b>Escritos y enviados conmigo al lado.</li>'
 '<li><b>Tu propia app</b>Para tus pacientes.</li>'
 '<li><b>Mi WhatsApp directo</b>Hasta el 23 de diciembre.</li></ol>'
 '<a class="btn" href="#agenda" data-cta="llevas">Elegir mi horario</a></section>'
 '<section class="ns aviso"><h2>Sin seguidores ni anuncios</h2><p>Se lo ofreces a tus pacientes de siempre. Con 30 personas en tu WhatsApp alcanza.</p></section>'
 '<section class="ns gar"><h2>Mi garantía</h2><ul>'
 '<li><b>Entrega</b>El jueves 17 está todo listo. Si falta algo, sigo hasta que esté.</li>'
 '<li><b>Recuperación</b>Si hiciste los dos días y escribiste a 30 personas, sigo contigo sin costo hasta que recuperes lo que pagaste.</li></ul></section>'
 '<section class="ns ahora"><h2>Por qué ahora</h2><ul>'
 '<li><b>Martes 15</b><span>Cierra la agenda.</span></li>'
 '<li><b>16 y 17</b><span>Los dos días de trabajo.</span></li>'
 '<li><b>Viernes 18</b><span>Me voy hasta enero.</span></li></ul></section>')
HERO_B2B = HERO_B2B.split('</header>')[0].replace('Armo el programa de tu centro en 3 días. Tu equipo no prepara nada.',
 'Un programa grupal online, dado por tus especialistas. Tus pacientes pagan una cuota mensual al centro.') + '</header>' + (
 '<section class="ns simple"><p class="n-et">Qué es, en simple</p><h2>Un grupo del centro, una vez por semana.</h2>'
 '<ol><li><b>1</b><p><strong>Tus especialistas dan un encuentro online</strong> por semana. Una hora.</p></li>'
 '<li><b>2</b><p><strong>Tus pacientes se anotan</strong> y pagan una cuota mensual, directo al centro.</p></li>'
 '<li><b>3</b><p><strong>Yo armo todo</strong> en 3 días: el programa, la página, el cobro y los mensajes.</p></li></ol></section>'
 '<section class="ns ejemplos"><p class="n-et">Por ejemplo</p><h2>Qué programa podría tener tu centro</h2>'
 '<ul><li><span>Psicología y nutrición</span>«8 semanas para ordenar tu relación con la comida»</li>'
 '<li><span>Infancia</span>«Grupo para padres: qué hacer en casa entre sesión y sesión»</li>'
 '<li><span>Kinesiología y movimiento</span>«Espalda sin dolor: cómo seguir después del alta»</li></ul>'
 '<p class="n-pie">Tener varios especialistas es la ventaja: cada semana lo da uno distinto. En la llamada te digo cuál armaría con tu equipo.</p>'
 '<a class="btn" href="#agenda" data-cta="ejemplos">Elegir horario</a></section>')
MAS_B2B = ('<section class="ns queda"><h2>Lo que te dejo armado</h2><ol>'
 '<li><b>El programa</b>Escrito con tus especialistas.</li>'
 '<li><b>La página de inscripción</b>Con cobro mensual a la cuenta del centro.</li>'
 '<li><b>Los mensajes</b>Para invitar a tus pacientes.</li>'
 '<li><b>El día que abren</b>Estoy 2 horas con tu recepción.</li></ol></section>'
 '<section class="ns gar"><h2>El riesgo lo cargo yo</h2><ul>'
 '<li><b>La mitad, contra entrega</b>La pagas cuando ya lo viste hecho.</li>'
 '<li><b>10 inscriptos o sigo</b>Si al 31 de marzo no hay 10, sigo sin costo hasta llegar.</li></ul></section>'
 '<section class="ns ahora"><h2>Por qué ahora</h2><ul>'
 '<li><b>Hasta el 14</b><span>Queda listo antes del 18.</span></li>'
 '<li><b>Jueves 17</b><span>Cierra.</span></li>'
 '<li><b>Enero</b><span>Bajan los turnos. La cuota sigue entrando.</span></li></ul></section>')
QUIEN = ''
CSS2 += ('.ns{padding:56px 24px}.ns h2{margin-bottom:24px}.n-et{font:800 12px Manrope,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--ac);margin-bottom:10px}'
 '.queda ol{gap:18px}.queda li{font-size:16px;color:#5A534A}.queda li b{font-size:19px;color:#2B2724}'
 '.suena ul{gap:12px}.gar ul{gap:14px}.ahora li{padding:16px 0}.llamada ol{gap:16px}'
 '.quees ol.dias{list-style:none;padding:0;margin:6px 0 0 6px;border-left:2px solid var(--ac);display:grid}.quees .dias li{padding:0 0 26px 20px;position:relative;list-style:none}.quees .n-et{color:var(--ac)}'
 '.simple{background:#fff}.simple ol{list-style:none;padding:0;display:grid;gap:22px}.simple li{display:flex;gap:16px;align-items:flex-start}'
 '.simple li b{flex:none;width:40px;height:40px;border-radius:50%;background:var(--ac);color:#fff;font:800 18px Manrope,sans-serif;display:grid;place-items:center}'
 '.simple li p{font-size:19px;line-height:1.4}'
 '.ejemplos ul{list-style:none;padding:0;display:grid;gap:14px}.ejemplos li{background:#fff;border-radius:12px;padding:18px;font-size:19px;line-height:1.3;font-weight:700}'
 '.ejemplos li span{display:block;font:800 12px Manrope,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--ac);margin-bottom:6px}'
 '.ejemplos .n-pie{font-weight:600;font-size:17px}'
 '@media(min-width:700px){.ns{padding:80px 24px}}')

# --- 8 dic 00:00 ARG, pedido de TCD: marca Tu Clínica Digital con logo; sistema y equipo en vez de WhatsApp directo;
#     garantía más clara; «no tomo clientes nuevos hasta abril»; centros: primero estudiamos el centro; ejemplos de verano ---
LOGO = '<p class="n-marca"><img src="https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/organico/logo.webp" alt="" width="34" height="34">Tu Clínica Digital</p>'
VIEJA = '<p class="n-marca">Tu Clínica Digital · Javo Katz</p>'
assert VIEJA in HERO_B2C and VIEJA in HERO_B2B
HERO_B2C = HERO_B2C.replace(VIEJA, LOGO)
HERO_B2B = HERO_B2B.replace(VIEJA, LOGO)
def _r(t, a, b):
    assert a in t, a[:50]
    return t.replace(a, b)
MAS_B2C = _r(MAS_B2C, '<li><b>Mi WhatsApp directo</b>Hasta el 23 de diciembre.</li>',
 '<li><b>Mi sistema, armado para ti</b>Lo que tardé 2 años en construir, listo en 2 días.</li><li><b>Mi equipo a tu lado</b>Te acompaña hasta el 23 de diciembre.</li>')
MAS_B2C = _r(MAS_B2C, '<li><b>Recuperación</b>Si hiciste los dos días y escribiste a 30 personas, sigo contigo sin costo hasta que recuperes lo que pagaste.</li>',
 '<li><b>Recuperación</b>Si envías los 30 mensajes y no recuperas tu inversión, sigo contigo sin costo hasta que la recuperes.</li>')
MAS_B2C = _r(MAS_B2C, '<li><b>Viernes 18</b><span>Me voy hasta enero.</span></li>',
 '<li><b>Hasta abril</b><span>No tomo clientes nuevos. De enero a marzo trabajo solo con quienes entran ahora.</span></li>')
# 8 dic 02:15 ARG, TCD: se paga en dos partes; la segunda el 10 de enero y solo si recuperó la inversión. Sin cifras en público.
MAS_B2C = _r(MAS_B2C, '<li><b>Recuperación</b>Si envías los 30 mensajes y no recuperas tu inversión, sigo contigo sin costo hasta que la recuperes.</li>',
 '<li><b>La otra mitad, después de que funcionó</b>Pagas una parte al entrar. La otra, el 10 de enero, cuando ya recuperaste con tu programa lo que pusiste.</li>'
 '<li><b>Recuperación</b>Si envías los 30 mensajes y no recuperas tu inversión, la segunda parte no la pagas y sigo contigo sin costo hasta que la recuperes.</li>')
MAS_B2B = _r(MAS_B2B, '<li><b>Enero</b><span>Bajan los turnos. La cuota sigue entrando.</span></li>',
 '<li><b>Hasta abril</b><span>No tomo centros nuevos. De enero a marzo trabajo solo con los que entran ahora.</span></li>')
HERO_B2B = HERO_B2B.split('</header>')[0] + '</header>' + (
 '<section class="ns simple"><p class="n-et">Qué es, en simple</p><h2>Un programa grupal de tu centro, con cuota mensual.</h2>'
 '<ol><li><b>1</b><p><strong>Primero estudio tu centro:</strong> cómo trabajan, qué abordaje usa cada especialista y qué necesitan hoy tus pacientes.</p></li>'
 '<li><b>2</b><p><strong>Con eso armo el programa.</strong> Un encuentro online por semana. Tus especialistas se turnan, en un orden pensado.</p></li>'
 '<li><b>3</b><p><strong>Tus pacientes se anotan</strong> y pagan una cuota mensual, directo al centro.</p></li></ol>'
 '<p class="n-pie">Lo armo yo, en 3 días. De tu equipo hace falta una hora por semana.</p></section>'
 '<section class="ns ejemplos"><p class="n-et">Por ejemplo, para este verano</p><h2>Qué programa podría tener tu centro</h2>'
 '<ul><li><span>Infancia, autismo y TDAH</span>«Verano en casa: rutinas, juego y encuentros sociales cuando no hay escuela»</li>'
 '<li><span>Psicología y nutrición</span>«Arrancar el año: 8 semanas para ordenar la comida después de las fiestas»</li>'
 '<li><span>Kinesiología y movimiento</span>«Vacaciones sin dolor: cómo seguir cuando el consultorio está cerrado»</li></ul>'
 '<p class="n-pie">En vacaciones la vida sigue, y tus pacientes necesitan saber qué hacer. En la llamada te digo qué programa armaría con tu equipo.</p>'
 '<a class="btn" href="#agenda" data-cta="ejemplos">Elegir horario</a></section>')
MAS_B2B = _r(MAS_B2B, '<li><b>El día que abren</b>', '<li><b>La maqueta de la app de tu centro</b>Con sus servicios, lista para mostrar.</li><li><b>El día que abren</b>')
MAS_B2B = _r(MAS_B2B, '<li><b>El programa</b>Escrito con tus especialistas.</li>', '<li><b>El estudio de tu centro</b>Tu método, tus especialistas y lo que piden tus pacientes.</li><li><b>El programa</b>Semana por semana, con qué especialista da cada encuentro.</li>')
# centros con la estética de TCD: noche y oro
CSS_B2B = CSS_B2B.replace('#12281F', '#10263A').replace('#1D3F31', '#1F4666').replace('#2C4A38', '#2B4E68')
CSS2 += '.nh .n-marca{display:flex;align-items:center;gap:10px;opacity:1;letter-spacing:.12em}.n-marca img{width:34px;height:34px;border-radius:50%}'

# --- 8 dic 00:23 ARG, pedido de TCD: explicar por qué no hay lugar hasta abril; legales en 10px; centros: paso 1 claro y soporte del equipo ---
ABRIL = ('<section class="ns abril"><p class="n-et">Por qué recién en abril</p><h2>Tomo pocos proyectos por año.</h2>'
 '<p>Cada proyecto lo armo yo, uno por uno. Y con cada cliente trabajo 90 días.</p>'
 '<p>De enero a marzo me dedico a quienes entraron en 2026. %s</p>'
 '<p><strong>El próximo lugar se abre en abril.</strong></p></section>')
MAS_B2C += ABRIL % 'Estos lugares de diciembre son los últimos del año.'
MAS_B2B += ABRIL % 'Estos centros de diciembre son los últimos del año.'
MAS_B2B = _r(MAS_B2B, '<li><b>El estudio de tu centro</b>Tu método, tus especialistas y lo que piden tus pacientes.</li>',
 '<li><b>El tema del programa, elegido para tu centro</b>Miro qué atienden y qué les piden sus pacientes, y elijo el tema que más les sirve.</li>')
a = MAS_B2B.index('<li><b>El día que abren</b>'); b = MAS_B2B.index('</li>', a) + 5
MAS_B2B = MAS_B2B[:a] + '<li><b>Soporte de mi equipo</b>Queda disponible durante las fiestas, para lo que haga falta.</li>' + MAS_B2B[b:]
CSS2 += ('.abril{background:#fff}.abril p{font-size:18px;line-height:1.45;margin-bottom:12px}.abril .n-et{margin-bottom:10px}'
 '.cierre .quien,.cierre .quien p,.cierre .quien a,.cierre footer,.cierre footer a{font-size:10px!important;line-height:1.5!important}')

# --- 8 dic 02:20 ARG, TCD: «largas, aburridas, mucho texto; salto cuántico». Versión 3: de 9,5 pantallas a la mitad.
#     Antes del calendario quedan solo 3 bloques visuales: los pasos, lo que queda hecho y la garantía en una frase.
#     Salen «¿Te suena?», «Sin seguidores», «Por qué ahora», «Por qué recién en abril» y «En la llamada» (pasan al calendario y a las preguntas).
def _hero(h):
    return h.split('</header>')[0] + '</header>'
HERO_B2C = _hero(HERO_B2C)
HERO_B2C = _r(HERO_B2C, 'En dos días armo contigo tu programa y el mensaje para ofrecérselo a tus pacientes de siempre.',
 'En 2 días dejo tu programa armado y ofrecido a tus pacientes de siempre.')
MAS_B2C = ('<section class="ns x3"><p class="n-et">Cómo es</p><h2>Dos días. <em>Listo.</em></h2>'
 '<ol class="pasos3"><li><b>16<small>dic</small></b><p>Armamos tu programa y publico tu página con el cobro.</p></li>'
 '<li><b>17<small>dic</small></b><p>Les escribes a tus pacientes, conmigo al lado.</p></li>'
 '<li class="fin"><b>1<small>ene</small></b><p>Empiezas el año con lugares ya pagados.</p></li></ol>'
 '<p class="chip">Sin seguidores ni anuncios. Con 30 contactos en tu WhatsApp alcanza.</p></section>'
 '<section class="ns x3 llevas"><p class="n-et">Te llevas</p><h2>Todo hecho.</h2>'
 '<ul class="tiles"><li>Tu programa</li><li>Tu página con cobro</li><li>Tus mensajes enviados</li><li>Tu propia app</li>'
 '<li>Mi sistema, armado para ti</li><li>Mi equipo, hasta el 23</li></ul>'
 '<a class="btn" href="#agenda" data-cta="llevas">Elegir mi horario</a></section>'
 '<section class="ns gar3"><p class="n-et">Mi garantía</p><h2>La otra mitad la pagas <em>después de que funcionó.</em></h2>'
 '<p>Una parte al entrar. La otra el 10 de enero, y solo si ya recuperaste lo que pusiste.</p>'
 '<p>Si envías los 30 mensajes y no lo recuperas, sigo contigo sin costo hasta que lo recuperes.</p></section>')
HERO_B2B = _hero(HERO_B2B)
MAS_B2B = ('<section class="ns x3"><p class="n-et">Qué es, en simple</p><h2>Un grupo de tu centro, <em>con cuota mensual.</em></h2>'
 '<ol class="pasos3"><li><b>1</b><p>Estudio tu centro y elijo el tema que más piden tus pacientes.</p></li>'
 '<li><b>2</b><p>Armo el programa: un encuentro online por semana. Tus especialistas se turnan.</p></li>'
 '<li class="fin"><b>3</b><p>Tus pacientes se anotan y pagan cada mes, directo al centro.</p></li></ol>'
 '<p class="chip">Lo armo yo, en 3 días. De tu equipo: una hora por semana.</p></section>'
 '<section class="ns x3 ejs"><p class="n-et">Por ejemplo, este verano</p><h2>Tu centro podría abrir</h2>'
 '<ul class="ej"><li><span>Infancia, autismo y TDAH</span>Verano en casa: rutinas, juego y encuentros sociales</li>'
 '<li><span>Psicología y nutrición</span>Arrancar el año: 8 semanas para ordenar la comida</li>'
 '<li><span>Kinesiología y movimiento</span>Vacaciones sin dolor: cómo seguir con el consultorio cerrado</li></ul>'
 '<p class="desliza">Desliza para ver más</p></section>'
 '<section class="ns x3 llevas"><p class="n-et">Te dejo armado</p><h2>Todo hecho.</h2>'
 '<ul class="tiles"><li>El tema, elegido para tu centro</li><li>El programa, semana por semana</li><li>La página con cobro mensual</li>'
 '<li>Los mensajes de invitación</li><li>La maqueta de tu app</li><li>Mi equipo, durante las fiestas</li></ul>'
 '<a class="btn" href="#agenda" data-cta="llevas">Elegir horario</a></section>'
 '<section class="ns gar3"><p class="n-et">El riesgo lo cargo yo</p><h2>La mitad, cuando <em>ya lo viste hecho.</em></h2>'
 '<p>Y si al 31 de marzo no hay 10 inscriptos, sigo sin costo hasta llegar.</p></section>')
CSS2 += ('.x3 h2{font-size:clamp(32px,9vw,46px);line-height:1.05;margin-bottom:22px}.x3 h2 em{color:var(--ac)}'
 '.pasos3{list-style:none;padding:0;display:grid;gap:10px}.pasos3 li{display:grid;grid-template-columns:64px 1fr;gap:16px;align-items:center;background:#fff;border-radius:16px;padding:16px 18px;box-shadow:0 10px 26px -20px #0007}'
 '.pasos3 b{font:800 32px/1 Manrope,sans-serif;color:var(--ac);text-align:center}.pasos3 b small{display:block;font-size:11px;letter-spacing:.14em;text-transform:uppercase;margin-top:4px}'
 '.pasos3 p{font-size:18px;line-height:1.3;font-weight:600;color:#2B2724}.pasos3 .fin{background:var(--ac)}.pasos3 .fin b,.pasos3 .fin p{color:#fff}'
 '.chip{margin-top:18px;font-size:15px;line-height:1.35;font-weight:700;color:#5A534A;border:1.5px dashed #0003;border-radius:12px;padding:12px 14px}'
 '.llevas{padding-top:8px}.tiles{list-style:none;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:10px}'
 '.tiles li{background:#fff;border-radius:14px;padding:38px 14px 16px;font:700 16px/1.25 Manrope,sans-serif;color:#2B2724;position:relative;box-shadow:0 10px 26px -20px #0007}'
 '.tiles li:before{content:"✓";position:absolute;left:14px;top:12px;width:22px;height:22px;border-radius:50%;background:var(--ac);color:#fff;font-size:12px;display:grid;place-items:center}'
 '.gar3{background:#211E1B;color:#F4EEE3;padding-top:64px;padding-bottom:64px}.gar3 .n-et{color:#E7C583}.gar3 h2{color:#F4EEE3;font-size:clamp(38px,10.5vw,56px);line-height:1.02;margin-bottom:20px}.gar3 h2 em{color:#E7C583}'
 '.gar3 p{font-size:18px;line-height:1.4;color:#F4EEE3;opacity:.9;margin-top:12px}'
 '.ejs{padding-top:8px}.ej{list-style:none;padding:0 0 6px;display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;margin-right:-24px!important;padding-right:24px;scrollbar-width:none}.ej::-webkit-scrollbar{display:none}'
 '.ej li{flex:none;width:76%;max-width:300px;min-height:170px;scroll-snap-align:start;background:var(--ac);color:#fff;border-radius:18px;padding:20px;font:700 21px/1.2 Manrope,sans-serif;display:flex;flex-direction:column;justify-content:flex-end}'
 '.ej li span{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:#E7C583;margin-bottom:auto}.ej li:nth-child(2){background:#211E1B}.desliza{font-size:13px;font-weight:700;color:#5A534A;margin-top:10px}'
 '@media(min-width:700px){.ej{overflow:visible;margin-right:auto!important}.ej li{flex:1;width:auto}.desliza{display:none}.tiles{grid-template-columns:repeat(3,1fr)}}')

# --- 8 dic 02:18 ARG, TCD: promesas más extremas, todo más claro, simple y directo; para quien quiere materializar AHORA («el año no terminó») ---
HERO_B2C = _r(HERO_B2C, 'Si atiendes 1 a 1 y cobras por sesión:', 'Atiendes 1 a 1. El año no terminó.')
HERO_B2C = _r(HERO_B2C, 'Empieza enero con pacientes <em>que ya pagaron.</em>', 'Cobra enero <em>antes de Navidad.</em>')
HERO_B2C = _r(HERO_B2C, 'En 2 días dejo tu programa armado y ofrecido a tus pacientes de siempre.',
 'En 2 días dejo tu programa armado y ofrecido a tus consultantes. <strong>La otra mitad la pagas después de que funcionó.</strong>')
MAS_B2C = _r(MAS_B2C, '<li class="fin"><b>1<small>ene</small></b><p>Empiezas el año con lugares ya pagados.</p></li>',
 '<li class="fin"><b>24<small>dic</small></b><p>Brindas con lugares de enero ya pagados.</p></li>')
MAS_B2C = ('<section class="ns ya"><h2>Para quien lo quiere <em>hecho ahora.</em></h2>'
 '<p>No en enero. No «cuando arranque el año».</p><p><strong>Quedan dos semanas. Alcanzan.</strong></p></section>') + MAS_B2C
HERO_B2B = _r(HERO_B2B, 'Un ingreso mensual para tu centro <em>que no depende de los turnos.</em>', 'Una cuota mensual para tu centro, <em>lista en 3 días.</em>')
HERO_B2B = _r(HERO_B2B, 'Un programa grupal online, dado por tus especialistas. Tus pacientes pagan una cuota mensual al centro.',
 'Un programa grupal online, dado por tus especialistas. <strong>La mitad la pagas cuando ya lo viste hecho.</strong>')
HERO_B2B = _r(HERO_B2B, 'Hasta el miércoles 16', 'Hasta el jueves 17')
MAS_B2B = ('<section class="ns ya"><h2>Tu centro puede abrirlo <em>este mes.</em></h2>'
 '<p>No hace falta prepararlo con tiempo. Lo armo yo.</p><p><strong>Tu equipo pone una hora por semana.</strong></p></section>') + MAS_B2B
CSS2 += ('.ya{padding-top:44px;padding-bottom:8px}.ya h2{font-size:clamp(34px,9.6vw,50px);line-height:1.04;margin-bottom:16px}.ya h2 em{color:var(--ac)}'
 '.ya p{font-size:20px;line-height:1.35;color:#2B2724;margin-bottom:6px}.n-sub strong{display:block;margin-top:8px}')

# --- 8 dic 02:45 ARG, TCD: «demasiado lejos aún; minimalista, fin de año, poca atención, tiene que impactar». Versión 4.
#     Una idea por pantalla, letra enorme (Archivo condensada), casi sin texto. Tres colores de la marca: noche, oro y papel.
#     Lo único que se mueve es la cuenta de días que quedan. La garantía tiene pantalla propia, en oro.
FUENTE4 = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Literata:ital,wght@1,500&display=swap">'
CUENTA4 = ('<script>(function(){var e=document.getElementById("cuenta4");if(!e)return;var d=Math.ceil((new Date(e.dataset.cierre)-new Date())/864e5);'
 'if(d>1)e.textContent="Quedan "+d+" días para agendar";else if(d===1)e.textContent="Queda 1 día para agendar";else if(d===0)e.textContent="Hoy cierra la agenda";})();</script>')
LOGO4 = '<p class="marca4"><img src="https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/organico/logo-chico.webp" alt="" width="30" height="30">Tu Clínica Digital</p>'
def _s4(clase, cuerpo): return '<section class="s4 %s">%s</section>' % (clase, cuerpo)
QUIEN4 = _s4('p4 quien4', '<img src="https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/centros/v3/mate-lago-m.webp" alt="Javo Katz frente al lago, en Bariloche" loading="lazy" width="600" height="600">'
 '<p class="it">Quién lo hace</p><h2 class="mid">Soy Javo Katz.</h2>'
 '<p class="tx">Hace más de 6 años trabajo con profesionales de la salud. Escribí 8 libros para ellos. Vivo en Bariloche.</p>')
HERO_B2C = ('<header class="hero s4 h4 n4">' + LOGO4 +
 '<div><img class="yo4" src="https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/centros/c-retrato-chico.webp" alt="Javo Katz" width="92" height="92" fetchpriority="high"><p class="it">Por primera y única vez</p><h1 id="titular" class="big">Te armo tu programa en 2 días y lo ofrecemos a tus pacientes <u>antes de Navidad.</u></h1>'
 '<p class="tx" id="bajada">Para que enero empiece con lugares ya pagados. Tú no preparas nada. <b>Es mi último trabajo del año. Me voy de vacaciones con mi familia, y mi negocio sigue andando por mi equipo y mis sistemas.</b></p></div>'
 '<div><a class="btn" href="#agenda" data-cta="arriba">Elegir mi horario</a>'
 '<p class="cuenta" id="cuenta4" data-cierre="2026-12-15T23:59:59-03:00">Agenda abierta hasta el martes 15</p></div></header>')
MAS_B2C = (
 _s4('g4', '<p class="tach"><s>Pagas todo y cruzas los dedos.</s></p><h2 class="big">La otra mitad la pagas <u>después de que funcionó.</u></h2>'
  '<p class="tx">La otra mitad, el 10 de enero. Y solo si ya recuperaste lo que pusiste.</p>'
  '<p class="tx">Si envías los 30 mensajes y no lo recuperas, sigo contigo sin costo hasta que lo recuperes.</p>') +
 _s4('p4', '<p class="tach"><s>Dos meses.</s></p><h2 class="big">Dos días.</h2><ol class="lin"><li><b>16 dic</b>Tu programa y tu página con cobro.</li>'
  '<li><b>17 dic</b>Tus mensajes, enviados a tus pacientes.</li><li class="oro"><b>24 dic</b><span>Tus pacientes ya pagaron su lugar de enero. <i>Brindas en paz.</i></span></li></ol>') +
 _s4('n4', '<h2 class="mid">Lo hago yo. Tú no preparas <i class="it">nada.</i></h2><ul class="lin chk"><li>Tu programa</li><li>Tu página con cobro</li>'
  '<li>Tus mensajes</li><li>Tu propia app</li><li>Mi equipo contigo hasta el 23</li></ul>'
  '<a class="btn" href="#agenda" data-cta="llevas">Elegir mi horario</a>') + CUENTA4)
HERO_B2B = ('<header class="hero s4 h4 n4">' + LOGO4 +
 '<div><img class="yo4" src="https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/centros/c-retrato-chico.webp" alt="Javo Katz" width="92" height="92" fetchpriority="high"><p class="it">Para centros de salud mental, física e integral</p><h1 id="titular" class="big">Le armo a tu centro un programa grupal con cuota mensual. <u>En 3 días.</u></h1>'
 '<p class="tx" id="bajada">Un grupo online que dan tus especialistas y tus pacientes pagan cada mes. Tu equipo no prepara nada. <b>Por primera y única vez. Son mis últimos centros del año: me voy de vacaciones con mi familia y mi negocio sigue andando por mi equipo y mis sistemas.</b></p></div>'
 '<div><a class="btn" href="#agenda" data-cta="arriba">Elegir horario</a>'
 '<p class="cuenta" id="cuenta4" data-cierre="2026-12-17T23:59:59-03:00">Agenda abierta hasta el jueves 17</p></div></header>')
MAS_B2B = (
 _s4('g4', '<p class="tach"><s>Pagas todo y esperas.</s></p><h2 class="big">La mitad, cuando <u>ya lo viste hecho.</u></h2>'
  '<p class="tx">Y si al 31 de marzo no hay 10 inscriptos, sigo sin costo hasta llegar.</p>') +
 _s4('p4', '<p class="tach"><s>Tres meses de reuniones.</s></p><h2 class="big">Tres pasos.</h2><ol class="lin num"><li><b>1</b>Estudio tu centro y elijo el tema.</li>'
  '<li><b>2</b>Armo el grupo: un encuentro online por semana. Tus especialistas se turnan.</li>'
  '<li><b>3</b>Tus pacientes se anotan y pagan cada mes, directo al centro.</li></ol>') +
 _s4('n4', '<h2 class="mid">Lo armo yo. Tu equipo pone <i class="it">una hora</i> por semana.</h2><ul class="lin chk"><li>El programa, semana por semana</li>'
  '<li>La página con cobro mensual</li><li>Los mensajes de invitación</li><li>La maqueta de tu app</li><li>Mi equipo, durante las fiestas</li></ul>'
  '<a class="btn" href="#agenda" data-cta="llevas">Elegir horario</a>') +
 _s4('p4', '<p class="it">Tres ideas, para que lo veas</p><h2 class="mid">Este verano tu centro podría abrir:</h2><ul class="lin ej4"><li><b>Verano en casa</b>Infancia, autismo y TDAH</li>'
  '<li><b>Arrancar el año</b>Psicología y nutrición</li><li><b>Vacaciones sin dolor</b>Kinesiología y movimiento</li></ul>') + QUIEN4 + CUENTA4)
CSS4 = (':root{--ac:#2B4E68;--terra:#2B4E68}'
 '.s4{padding:84px 26px;text-align:center;display:flex;flex-direction:column;justify-content:center;gap:0}'
 '.s4>*{max-width:600px;width:100%;margin-left:auto;margin-right:auto}'
 '.n4{background:#2B4E68 url(\"data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 width=%27240%27 height=%27240%27%3E%3Cfilter id=%27n%27%3E%3CfeTurbulence type=%27fractalNoise%27 baseFrequency=%27.85%27 numOctaves=%272%27 stitchTiles=%27stitch%27/%3E%3CfeColorMatrix values=%270 0 0 0 1 0 0 0 0 1 0 0 0 0 1 .22 0 0 0 -.08%27/%3E%3C/filter%3E%3Crect width=%27100%25%27 height=%27100%25%27 filter=%27url(%23n)%27/%3E%3C/svg%3E\");color:#FBF8F1}.g4{background:#1C3345 url(\"data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 width=%27240%27 height=%27240%27%3E%3Cfilter id=%27n%27%3E%3CfeTurbulence type=%27fractalNoise%27 baseFrequency=%27.85%27 numOctaves=%272%27 stitchTiles=%27stitch%27/%3E%3CfeColorMatrix values=%270 0 0 0 1 0 0 0 0 1 0 0 0 0 1 .22 0 0 0 -.08%27/%3E%3C/filter%3E%3Crect width=%27100%25%27 height=%27100%25%27 filter=%27url(%23n)%27/%3E%3C/svg%3E\");color:#FBF8F1}.p4{background:#F4EEE3;color:#1C3345}'
 '.s4 .big,.s4 .mid{font-family:Manrope,sans-serif;font-weight:800;letter-spacing:-.035em;text-wrap:balance;margin:0 auto;color:inherit;text-align:center}'
 '.s4 .big{font-size:clamp(46px,13.2vw,92px);line-height:1}.hero .big{font-size:clamp(36px,10.2vw,76px);line-height:1.04}.s4 .mid{font-size:clamp(34px,9.6vw,64px);line-height:1.06}'
 '.s4 u,.s4 i.it,.lin li i{font-family:Literata,serif;font-style:italic;font-weight:500;letter-spacing:-.01em;text-decoration:none;color:#E7C583}'
 '.p4 u,.p4 i.it,.p4 .lin li i{color:#2B4E68}'
 '.s4 p.it{font:italic 500 21px/1.2 Literata,serif;margin:0 auto 16px;color:#E7C583}.p4 p.it{color:#2B4E68}'
 '.s4 .tach{font:800 22px/1.1 Manrope,sans-serif;letter-spacing:-.02em;margin:0 auto 14px;opacity:.5}.s4 s{text-decoration:line-through;text-decoration-thickness:1.5px}'
 '.s4 p.tx{font:500 18px/1.5 Manrope,sans-serif;margin:24px auto 0;max-width:30ch;color:inherit;opacity:.92}.s4 p.tx+p.tx{margin-top:12px;opacity:.75}'
 '.s4 p.tx b{display:block;margin-top:12px;font-weight:700;color:#E7C583}'
 '.hero.h4{min-height:100svh;padding:18px 26px 96px;justify-content:space-between;gap:28px;overflow:visible}'
 '.marca4{display:flex;align-items:center;justify-content:center;gap:10px;font:800 13px Manrope,sans-serif;letter-spacing:.04em;margin:0 auto}.marca4 img{width:30px;height:30px;border-radius:50%}'
 '.s4 .btn{max-width:420px;margin:34px auto 0;background:#E7C583;color:#1C3345;border-radius:99px;font:800 18px Manrope,sans-serif;padding:19px}'
 '.cuenta{font:600 14px Manrope,sans-serif;margin-top:14px;text-align:center;color:#E7C583}'
 '.lin{list-style:none;padding:0;margin-top:38px;border-top:1px solid #1C334533;text-align:left}'
 '.lin li{display:grid;grid-template-columns:84px 1fr;gap:14px;align-items:baseline;padding:19px 0;border-bottom:1px solid #1C334533;font:600 18px/1.35 Manrope,sans-serif}'
 '.lin b{font:800 20px/1 Manrope,sans-serif;letter-spacing:-.02em;color:#2B4E68}.lin.num li{grid-template-columns:34px 1fr}.lin.num b{font-size:26px}'
 '.lin li.oro b{color:#7A5F33}.lin li i{font-size:1.12em}'
 '.lin.chk,.lin.chk li{border-color:#FBF8F133}.lin.chk li{grid-template-columns:24px 1fr;align-items:center;font-size:19px}'
 '.lin.chk li:before{content:"";width:24px;height:24px;background:url(\"data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 24 24%27%3E%3Ccircle cx=%2712%27 cy=%2712%27 r=%2711%27 fill=%27none%27 stroke=%27%23E7C583%27 stroke-width=%271.4%27/%3E%3Cpath d=%27M7 12.4l3.4 3.4 6.6-7.2%27 fill=%27none%27 stroke=%27%23E7C583%27 stroke-width=%271.6%27 stroke-linecap=%27round%27 stroke-linejoin=%27round%27/%3E%3C/svg%3E\") center/contain no-repeat}'
 '.lin.ej4 li{grid-template-columns:1fr;gap:5px;font-size:15px;font-weight:500}.lin.ej4 b{font-size:26px;color:#1C3345}'
 '.com{font:italic 500 110px/.6 Literata,serif;color:#2B4E68;display:block;height:50px;opacity:.35}.cita4 s{opacity:.4}.cita4 p.tx{font-size:15px}'
 '.yo4{width:92px;height:92px;border-radius:50%;object-fit:cover;object-position:50% 20%;border:2px solid #E7C583;margin:0 auto 18px;display:block}'
 '.quien4 img{width:100%;max-width:420px;aspect-ratio:1;object-fit:cover;border-radius:18px;margin-bottom:30px}.quien4{padding-bottom:40px}'
 '.casos{padding-top:64px!important}'
 '.fija,.agenda .btn,.cierre .btn{background:#E7C583!important;color:#1C3345!important;border-radius:99px!important}'
 '@media(min-width:700px){.s4{padding:120px 24px}.hero.h4{padding-bottom:70px}.s4>*{max-width:680px}.s4 p.tx{font-size:21px;max-width:36ch}.lin li{font-size:20px;grid-template-columns:110px 1fr}.lin.chk li{grid-template-columns:28px 1fr;font-size:21px}.lin.num li{grid-template-columns:44px 1fr}.s4 .tach{font-size:26px}.s4 p.it{font-size:25px}.yo4{width:112px;height:112px}.quien4 img{max-width:380px}}'
 '@media(min-width:1000px){.s4>*{max-width:760px}.s4 .big{font-size:96px}.hero .big{font-size:84px}.s4 .mid{font-size:68px}.hero.h4{min-height:88vh}.lin li{font-size:21px}}')

# --- 9 dic 17:10 ARG, TCD: «programa de enero no se entiende; la foto arriba no convence; llévalas al máximo». Versión 7.
#     Arriba: antes → después en una imagen (sin foto chica); la promesa dice qué se arma, en palabras de todos los días.
#     La foto de Javo va en «Quién te acompaña». Sin precios ni cupos. Solo consultantes con vínculo, uno por uno.
def _vs(a1, a2, a3, b1, b2, b3):
    return ('<div class="vs"><div class="vs-a"><small>%s</small><p>%s</p><span>%s</span></div><div class="vs-f">→</div>'
            '<div class="vs-b"><small>%s</small><p>%s</p><span>%s</span></div></div>' % (a1, a2, a3, b1, b2, b3))
def _dos(ta, ia, tb, ib):
    li = lambda L: ''.join('<li>%s</li>' % i for i in L)
    return ('<div class="dos"><div class="d-a"><small>%s</small><ul>%s</ul></div><div class="d-b"><small>%s</small><ul>%s</ul></div></div>' % (ta, li(ia), tb, li(ib)))
def _hero7(eyebrow, h1, tx, vs, boton, cierre):
    return ('<header class="hero s4 h4 n4">' + LOGO4 + '<div><p class="it">' + eyebrow + '</p><h1 id="titular" class="big">' + h1 + '</h1>'
      '<p class="tx" id="bajada">' + tx + '</p>' + vs + '</div><div><a class="btn" href="#agenda" data-cta="arriba">' + boton + '</a>'
      '<p class="cuenta" id="cuenta4" data-cierre="' + cierre[0] + '">' + cierre[1] + '</p></div></header>')
QUIEN7 = _s4('p4 quien4', '<img src="https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/centros/v3/mate-lago-m.webp" alt="Javo Katz frente al lago, en Bariloche" loading="lazy" width="600" height="600">'
 '<p class="it">Quién te acompaña</p><h2 class="mid">Soy Javo Katz.</h2>'
 '<p class="tx">Hace más de 6 años trabajo con profesionales de la salud. Escribí 8 libros para ellos. Vivo en Bariloche. La llamada es conmigo.</p>')
def _paso(items, cls=''):
    return '<ol class="lin %s">%s</ol>' % (cls, ''.join('<li><b>%s</b>%s</li>' % i for i in items))

FOTO8 = 'https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/centros/v3/retrato.webp'
FOTO_C = 'https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/centros/v3/javo-nieve-m.webp'
def _hero8(eyebrow, h1, tx, chips, boton, cierre, fiesta=None, foto=None):
    f = lambda a, b: ' data-f="%s"' % b if fiesta else ''
    return ('<header class="hero s4 h4 n4 h8">' + LOGO4 +
      '<figure class="f8"><img src="' + (foto or FOTO8) + '" alt="Javo Katz" width="600" height="750" fetchpriority="high" decoding="async"><figcaption>Javo Katz<small>Tu Clínica Digital</small></figcaption></figure>'
      '<div class="t8"><p class="it up8">' + eyebrow + '</p><h1 id="titular" class="big up8">' + h1 + '</h1><p class="tx up8" id="bajada">' + tx + '</p>'
      '<ul class="chips up8">' + ''.join('<li>%s</li>' % c for c in chips) + '</ul>'
      '<a class="btn up8" href="#agenda" data-cta="arriba">' + boton + '</a>'
      '<p class="cuenta" id="cuenta4" data-cierre="' + cierre[0] + '">' + cierre[1] + '</p></div></header>')
ICO = {
 'doc':'<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
 'card':'<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4"/>',
 'chat':'<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
 'mega':'<path d="M4 10v4h3l8 4V6L7 10z"/><path d="M18 9a4 4 0 010 6"/>',
 'phone':'<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 18h2"/>',
 'users':'<circle cx="9" cy="9" r="3"/><circle cx="17" cy="10" r="2.4"/><path d="M3 20c0-3.5 2.8-6 6-6s6 2.5 6 6M15 15c3 0 6 1.6 6 5"/>',
 'cal':'<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
 'chart':'<path d="M4 20V4M4 20h16"/><path d="M8 15l4-4 3 3 5-6"/>',
 'check':'<circle cx="12" cy="12" r="9"/><path d="M8 12.4l2.8 2.8L16 9.5"/>',
 'door':'<path d="M6 21V4h9v17M4 21h16"/><circle cx="12" cy="13" r=".8"/>',
 'mock':'<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4M7 9h6M7 12h4"/>',
 'send':'<path d="M3 11l18-8-8 18-2-8z"/>',
}
def _i(k): return '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % ICO[k]
def _regalo8(titulo, items):
    return _s4('p4 kit8', '<p class="it">El regalo</p><h2 class="mid">' + titulo + '</h2><div class="kit">' +
      ''.join('<div class="k"><div class="k-i">%s</div><b>%s</b><span>%s</span><em>Te sirve para %s</em></div>' % (_i(k), b, s, u) for k, b, s, u in items) +
      '</div><p class="tx"><b>Es un regalo. Si te sirve y te interesa, te cuento más.</b></p>')
def _todo8(titulo, sub, items):
    return _s4('n4 todo8', '<p class="it">Después, si quieres</p><h2 class="mid">' + titulo + '</h2><p class="tx">' + sub + '</p><ul class="ico8">' +
      ''.join('<li><span>%s</span><b>%s</b></li>' % (_i(k), s) for k, s in items) + '</ul>' +
      '<a class="btn" href="#agenda" data-cta="todo">Reservar mi llamada</a>')
S8 = ('<script>(function(){document.querySelectorAll("[data-ver]").forEach(function(b){b.addEventListener("click",function(){[].forEach.call(document.querySelectorAll(".casos .t"),function(x){if(x.dataset.nombre===b.dataset.ver)x.click()})})});var q=document.querySelectorAll(".s4:not(.hero)");if("IntersectionObserver"in window&&!matchMedia("(prefers-reduced-motion:reduce)").matches){var o=new IntersectionObserver(function(a){a.forEach(function(x){if(x.isIntersecting){x.target.classList.add("on");o.unobserve(x.target)}})},{rootMargin:"0px 0px -8% 0px"});q.forEach(function(e){e.classList.add("rv8");o.observe(e)})}'
 'var F=document.querySelector("[data-fiesta]");if(F&&Date.now()>=Date.parse("2026-12-18T00:00:00-03:00")){F.hidden=false;var e=document.querySelector(".t8 .it");if(e)e.textContent="Llamadas desde el 4 de enero · Precio 2026 congelado";var c=document.getElementById("cuenta4");if(c){c.removeAttribute("data-cierre");c.textContent="Bonus de fiestas: kit de mensajes · Reserva hasta el 31 de diciembre"}var k=document.querySelector(".kit8 .it");if(k)k.textContent="Bonus de fiestas";var ch=document.querySelector(".chips li:last-child");if(ch)ch.textContent="Precio 2026 congelado"}})();</script>')
CUENTA4 += S8

# --- 10 dic, TCD: «¿QUÉ ES EL REGALO?» en grande con mockups (oferta + mensaje en celular) y servicios premium. Versión 15.
ICO.update({
 'web':'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M6.5 6.5h.01M9.5 6.5h.01M8 14h8M8 17h5"/>',
 'funnel':'<path d="M3 5h18l-7 8v6l-4-2v-4z"/>',
 'crm':'<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.6 2.7-6 6-6s6 2.4 6 6"/><path d="M16 7h5M16 11h5M18 15h3"/>',
 'target':'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2"/>',
 'film':'<rect x="3" y="6" width="14" height="12" rx="2"/><path d="M17 10l4-2v8l-4-2"/><circle cx="8" cy="12" r="2"/>',
 'star':'<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
})
def _doc9(titulo, sub, filas, cobro):
    return ('<div class="mk9 doc9"><div class="bar9"><i></i><i></i><i></i><span>Ejemplo</span></div><h3>' + titulo + '</h3><p class="s9">' + sub + '</p><ol>' +
      ''.join('<li><b>%s</b>%s</li>' % f for f in filas) + '</ol><div class="cobro9"><small>Cómo se cobra</small>' + cobro + '</div><span class="bt9">Quiero inscribirme</span></div>')
def _cel9(quien, msg):
    return ('<div class="mk9 cel9"><div class="top9"><span class="av9"></span><div><b>' + quien + '</b><small>en línea</small></div></div><div class="chat9">'
      '<p class="bu9">' + msg + '</p><p class="bu9 r9">Sí, cuéntame</p></div><div class="in9">Escribe un mensaje</div></div>')
def _regalo9(c1, mock1, c2, mock2):
    return _s4('p4 kit8 reg9', '<p class="it">El regalo</p><h2 class="qe9">¿Qué es<br><u>el regalo?</u></h2>'
      '<p class="tx lead9">Dos cosas que preparo yo, para ti, antes de la llamada. Te las entrego listas, sin costo.</p>'
      '<div class="par9"><div class="uno9"><span class="n9">1</span><b>' + c1 + '</b>' + mock1 + '</div><div class="uno9"><span class="n9">2</span><b>' + c2 + '</b>' + mock2 + '</div></div>'
      '<p class="tx cierre9">Para que tu trabajo <b>genere ingresos, ayude, sane, convoque y crezca.</b></p>'
      '<p class="tx"><b>Es un regalo. Si te sirve y te interesa, te cuento más.</b></p>')
FOTOS9 = ''.join('<img src="' + 'https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/centros/v3/' + f + '.webp" alt="Detrás de cámara" loading="lazy" width="240" height="300">' for f in ('rod-grupo','rod-micro','rod-pizarra'))
def _serv9(titulo, sub, items):
    return _s4('n4 serv9', '<p class="it">Después, si quieres</p><h2 class="mid">' + titulo + '</h2><p class="tx">' + sub + '</p><ul class="sv9">' +
      ''.join('<li><span class="ic9">%s</span><div><b>%s</b><small>%s</small></div></li>' % (_i(k), t, d) for k, t, d in items) + '</ul>'
      '<a class="btn" href="#agenda" data-cta="todo">Reservar mi llamada</a>')
SERV9 = [('star','Tu programa de alto valor','Lo que ofreces, armado para cobrarlo bien.'),
 ('web','Tu página web','Donde te encuentran y te eligen.'),
 ('funnel','Tus embudos de venta','El camino que lleva a un desconocido a reservar contigo.'),
 ('crm','Tu CRM','Cada persona que te escribe, ordenada y con seguimiento.'),
 ('cal','Tus calendarios','Reservan solos. Tú solo atiendes.'),
 ('target','Campañas en Meta Ads','Anuncios en Instagram y Facebook que traen consultantes.'),
 ('users','Entrenamiento de ventas para tu equipo','Tu equipo sabe qué decir y cómo responder.'),
 ('phone','Tu propia app','Con tu marca, para tus consultantes.'),
 ('film','Rodaje en 4K en Bariloche','Videos tuyos, grabados con calidad de cine.')]
CSS4 += ('.qe9{font:800 clamp(42px,13vw,72px)/1 Manrope,sans-serif;letter-spacing:-.03em;margin:10px auto 0;text-align:center;color:#1C3345}.qe9 u{font-family:Literata,serif;font-style:italic;font-weight:500;color:#2B4E68;text-decoration:none;background:linear-gradient(#E7C583,#E7C583) 0 100%/100% 4px no-repeat;padding-bottom:4px}'
 '.lead9{font:600 clamp(19px,5vw,24px)/1.35 Manrope,sans-serif!important;max-width:26ch!important;margin-top:22px!important;opacity:1!important}'
 '.par9{display:grid;gap:34px;margin:34px auto 0;max-width:980px}.uno9{position:relative;display:flex;flex-direction:column;align-items:center;gap:16px}.uno9>b{font:800 clamp(20px,5.4vw,26px)/1.2 Manrope,sans-serif;color:#1C3345;max-width:22ch;text-align:center}'
 '.n9{width:38px;height:38px;border-radius:50%;background:#2B4E68;color:#E7C583;display:grid;place-items:center;font:800 18px Manrope,sans-serif}'
 '.mk9{background:#fff;border-radius:20px;box-shadow:0 28px 50px -28px #1C3345AA,0 0 0 1px #1C334518;width:100%;max-width:360px;text-align:left}'
 '.doc9{padding:0 20px 22px;overflow:hidden}.bar9{display:flex;align-items:center;gap:6px;margin:0 -20px 16px;padding:11px 16px;background:#2B4E68}.bar9 i{width:9px;height:9px;border-radius:50%;background:#E7C583;opacity:.8}.bar9 span{margin-left:auto;font:700 11px Manrope,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#FBF8F1;opacity:.8}'
 '.doc9 h3{font:800 20px/1.2 Manrope,sans-serif;color:#1C3345;margin:0}.doc9 .s9{font:500 14px/1.35 Manrope,sans-serif;color:#4A5A66;margin:6px 0 14px}.doc9 ol{list-style:none;padding:0;margin:0}.doc9 li{display:grid;grid-template-columns:78px 1fr;gap:8px;padding:9px 0;border-top:1px solid #1C334518;font:500 14px/1.3 Manrope,sans-serif;color:#33434F}.doc9 li b{font:800 13px Manrope,sans-serif;color:#2B4E68}'
 '.cobro9{margin-top:12px;background:#F4EEE3;border-radius:12px;padding:10px 14px}.cobro9 small{display:block;font:700 11px Manrope,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#7A5F33}.cobro9{font:700 15px/1.3 Manrope,sans-serif;color:#1C3345}.bt9{display:block;margin-top:14px;text-align:center;background:#E7C583;color:#1C3345;border-radius:99px;padding:12px;font:800 15px Manrope,sans-serif}'
 '.cel9{border-radius:32px;border:7px solid #1C3345;background:#E9E2D5;overflow:hidden;max-width:300px;box-shadow:0 30px 50px -26px #1C3345CC}.top9{display:flex;align-items:center;gap:10px;padding:12px 14px;background:#2B4E68;color:#FBF8F1}.top9 b{display:block;font:800 15px Manrope,sans-serif}.top9 small{font:500 11px Manrope,sans-serif;opacity:.75}.av9{width:34px;height:34px;border-radius:50%;background:#E7C583}'
 '.chat9{padding:16px 12px;display:flex;flex-direction:column;gap:10px}.bu9{margin:0;max-width:88%;background:#fff;border-radius:4px 16px 16px 16px;padding:11px 13px;font:500 14px/1.4 Manrope,sans-serif;color:#1C3345;box-shadow:0 2px 0 #0001}.bu9.r9{align-self:flex-end;background:#D9F0C7;border-radius:16px 4px 16px 16px}.in9{margin:0 10px 12px;background:#fff;border-radius:99px;padding:10px 14px;font:500 13px Manrope,sans-serif;color:#8896A0}'
 '.cierre9{font:600 clamp(18px,4.8vw,22px)/1.4 Manrope,sans-serif!important;margin-top:36px!important;max-width:28ch!important}.cierre9 b{display:inline!important;color:#2B4E68!important;font-size:inherit!important}'
 '.sv9{list-style:none;padding:0;margin:32px auto 0;max-width:1000px;display:grid;gap:12px;text-align:left}.sv9 li{display:flex;align-items:center;gap:16px;padding:16px 18px;border-radius:20px;background:linear-gradient(135deg,#FBF8F118,#FBF8F108);border:1px solid #E7C58355}'
 '.ic9{flex:none;width:58px;height:58px;border-radius:50%;display:grid;place-items:center;color:#E7C583;background:radial-gradient(circle at 30% 25%,#34607F,#1C3345);box-shadow:0 0 0 1.5px #E7C583 inset,0 10px 20px -10px #000}.ic9 svg{width:28px;height:28px;stroke-width:1.4}'
 '.sv9 b{display:block;font:800 clamp(17px,4.6vw,20px)/1.2 Manrope,sans-serif;color:#FBF8F1}.sv9 small{display:block;margin-top:4px;font:500 14px/1.35 Manrope,sans-serif;color:#FBF8F1;opacity:.72}'
 '.rod9{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:30px auto 0;max-width:560px}.rod9 img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:14px;box-shadow:0 14px 26px -16px #000}.pie9{font-size:14px!important;opacity:.6!important;margin-top:10px!important}'
 '@media(min-width:760px){.par9{grid-template-columns:1fr 1fr;align-items:start;max-width:820px}.sv9{grid-template-columns:1fr 1fr}.uno9{gap:20px}}@media(min-width:1000px){.sv9{grid-template-columns:1fr 1fr 1fr}.sv9 li{flex-direction:column;text-align:center;padding:26px 18px}}')


IMG8 = "https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/casos/"
TAPAS = ''.join('<img src="https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/tapas/%s-chica.webp" alt="" loading="lazy" width="48" height="70">' % n for n in ('sanadores','heroe','bosque','lago','montana','rio','viento','libertades'))
def _hola8(foto):
    return _s4('p4 porque8', '<img class="yo8" src="' + foto + '" alt="Javo Katz" loading="lazy" width="600" height="600">'
      '<h2 class="mid">Hola, soy <u>Javo Katz.</u></h2>'
      '<p class="tx lead8">Vengo de una familia de psicólogos, terapeutas y médicos.</p>'
      '<ul class="auto8"><li>Mentor de negocios digitales</li><li>Abogado</li><li>Experto en IA</li><li>Escritor de 8 libros</li></ul>'
      '<p class="tx">Mi propósito es ayudar a quienes sanan, para que colaboren con la salud y el bienestar integral de la humanidad.</p>'
      '<p class="tx">Por eso escribí 8 libros para ellos y creé la Colección Sanadores Libres.</p><div class="tapas">' + TAPAS + '</div>'
      '<h2 class="mid sub8">¿Por qué te hago <u>este regalo?</u></h2>'
      '<p class="tx">Hace más de 6 años trabajo con profesionales de la salud. Este regalo es mi forma de mostrarte cómo trabajo, sin riesgo: lo ves hecho y decides con algo real en la mano.</p>'
      '<p class="tx">Si te sirve, puedo seguir ayudándote con mis programas y servicios. Si no, el regalo es tuyo igual.</p>')
def _testi8(nombre, key, img, frase='', cls=''):
    q = ('<span class="com">“</span><blockquote class="mid ' + cls + '">' + frase + '</blockquote>') if frase else '<h2 class="mid">Con quien <u>ya trabajé</u></h2>'
    return _s4('p4 cita4 testi8', q + '<button type="button" class="tv8" data-ver="' + key + '" aria-label="Ver el video de ' + nombre + '">'
      '<img src="' + IMG8 + img + '" alt="' + nombre + '" loading="lazy" width="96" height="96"><span><b>' + nombre + '</b>Trabajó conmigo · ver su video</span></button>')
MATE = 'https://cdn.jsdelivr.net/gh/learners417/landings@main/imgs/centros/v3/mate-lago-m.webp'
HERO_B2C = _hero8('Para profesionales con la agenda llena',
  'Te armo el sistema para que tu consulta <u>cobre sin depender de tus horas.</u>',
  'Para quien ya tiene demanda y no tiene más horas. Te entrego tu oferta de enero armada en una llamada de 30 minutos. Es un regalo.',
  ['Sin costo', 'Sin compromiso', 'Solo 7 lugares'], 'Quiero mi regalo', ('2026-12-17T23:59:59-03:00', 'Últimas fechas · Llamadas hasta el jueves 17'), fiesta=True)
MAS_B2C = (
 _regalo9('Tu oferta de enero, ya armada', _doc9('Tu programa de enero', 'Para consultantes que quieren lograr [su resultado]', [('Semana 1','Empezamos: dónde estás hoy y a dónde quieres llegar'),('Semana 2','Primeros pasos con tu acompañamiento'),('Semana 3','Seguimos y ajustamos juntos'),('Semana 4','Cierre y siguiente paso')], 'Un solo pago al inscribirse'),
   'Los mensajes para tus contactos, ya escritos', _cel9('Tu consultante', 'Hola [nombre], ¿cómo estás? En enero abro un programa de acompañamiento para quienes ya trabajaron conmigo. Pensé en ti. ¿Te cuento cómo es?')) +
 _hola8(MATE) +
 _testi8('Ani Martínez', 'Ani', '6abc83aa6c64b8e488a2f025-ani.webp', 'Nadie me pide rebaja. <s>Antes me pedían todo el tiempo.</s>') +
 _s4('p4', '<h2 class="mid">Cómo <i class="it">funciona</i></h2>' + _paso([('1','Reservas tu horario.'),('2','Apenas reservas, te aparece un formulario corto. Lo completas y lo envías.'),
  ('3','Preparo tu regalo con lo que me contaste.'),('4','Nos reunimos 30 minutos: te lo entrego, te lo explico y lo conversamos.'),
  ('5','Te cuento en qué más puedo ayudarte, con tu campaña de Navidad y todo lo que sigue.'),('6','Tú eliges si seguimos trabajando juntos. Sin compromiso ni presión.')], 'num') +
  '<a class="btn" href="#agenda" data-cta="llevas">Quiero mi regalo</a>') +
 _serv9('Si quieres seguir, <u>esto lo hago por ti</u>', 'Todo lo que armo, de punta a punta. Yo lo hago, tú lo usas.', SERV9) +
 _s4('n4', '<h2 class="mid">Es para ti <i class="it">si</i></h2><ul class="lin"><li><b>1</b>Atiendes hace 5 años o más.</li><li><b>2</b>Tu agenda está llena o tienes lista de espera.</li>'
  '<li><b>3</b>Si paras, se para todo.</li></ul>'
  '<p class="tx"><b>No es para ti si estás buscando tus primeros consultantes.</b> Para ese momento escribí mis libros, y te van a servir más que una llamada.</p>'
  '<p class="tx">No es una venta ni una demo. Lo que armamos es tuyo, sigamos juntos o no. Escribimos solo a consultantes con quienes ya tienes vínculo, con tu criterio profesional.</p><p class="tx fiesta" data-fiesta="1" hidden><b>Precio 2026 congelado si reservas antes del 31 de diciembre.</b></p>') + CUENTA4)
HERO_B2B = _hero8('Para centros de salud y bienestar integral con 5 profesionales o más',
  'Le armo a tu centro un ingreso mensual <u>que no depende del turno de cada día.</u>',
  'Te entrego la suscripción mensual de tu centro, armada, en una llamada de 20 minutos. Es un regalo.',
  ['Sin costo', 'Sin compromiso', 'Solo 3 centros'], 'Quiero el regalo para mi centro', ('2026-12-17T23:59:59-03:00', 'Últimas fechas · Llamadas hasta el jueves 17'), foto=FOTO_C)
MAS_B2B = (
 _regalo9('La suscripción mensual de tu centro, ya armada', _doc9('Grupo mensual de tu centro', 'Lo da uno de tus especialistas, online, cada semana', [('Semana 1','Encuentro grupal con tu especialista'),('Semana 2','Ejercicios y práctica en casa'),('Semana 3','Encuentro grupal y dudas'),('Semana 4','Cierre del mes y renovación')], 'Una cuota cada mes, directo a tu centro'),
   'Los mensajes para tus contactos, ya escritos', _cel9('Tu consultante', 'Hola [nombre], desde enero en [tu centro] abrimos un grupo mensual online, con nuestros especialistas. Te lo reservo si quieres. ¿Te cuento cómo funciona?')) +
 _hola8(MATE) +
 _testi8('Rosana', 'Rosana', '6aa0b1e2fb76acb4a93c0ffd.webp', '23 años atendiendo y este año por primera vez dejé de sentir que mi trabajo me estaba comiendo viva.', 'q8') +
 _s4('p4', '<h2 class="mid">Cómo <i class="it">funciona</i></h2>' + _paso([('1','Reservas tu horario.'),('2','Apenas reservas, te aparece un formulario corto. Lo completas y lo envías.'),
  ('3','Preparo la suscripción de tu centro con lo que me contaste.'),('4','Nos reunimos 20 minutos: te la entrego, te la explico y la conversamos.'),
  ('5','Te cuento en qué más puedo ayudarte, con todo lo que sigue.'),('6','Tú eliges si seguimos trabajando juntos. Sin compromiso ni presión.')], 'num') +
  '<a class="btn" href="#agenda" data-cta="llevas">Quiero el regalo para mi centro</a>') +
 _serv9('Si quieres seguir, <u>esto lo hago por tu centro</u>', 'Todo lo que armo, de punta a punta. Yo lo hago, tu equipo lo usa.', SERV9) +
 _s4('n4', '<h2 class="mid">Es para ti <i class="it">si</i></h2><ul class="lin"><li><b>1</b>Tu centro tiene 5 profesionales o más.</li><li><b>2</b>Los gastos llegan fijos y el ingreso, turno por turno.</li>'
  '<li><b>3</b>Todo termina pasando por ti.</li><li><b>4</b>Quien decide puede estar en la llamada.</li></ul>'
  '<p class="tx"><b>No es para ti si tu centro recién arranca</b> o todavía busca sus primeros consultantes.</p>'
  '<p class="tx">No es una venta ni una demo. Lo que armamos es del centro, sigamos juntos o no. Escribimos solo a consultantes que ya tienen vínculo con el centro.</p>') + CUENTA4)
CSS4 += ('.yo8{width:120px;height:120px;border-radius:50%;object-fit:cover;object-position:50% 20%;border:3px solid #2B4E68;margin:0 auto 20px;display:block}.auto8{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:26px auto 0}.auto8 li{background:#2B4E68;color:#FBF8F1;border-radius:99px;padding:8px 14px;font:700 14px Manrope,sans-serif}'
 '.tv8{display:flex;align-items:center;gap:14px;margin:26px auto 0;background:#fff;border:0;border-radius:18px;padding:12px 16px 12px 12px;text-align:left;cursor:pointer;box-shadow:0 14px 30px -20px #1C334566;max-width:380px;width:100%}.tv8 img{width:84px;height:84px;border-radius:14px;object-fit:cover;flex:none}.tv8 b{display:block;font:800 18px Manrope,sans-serif;color:#1C3345}.tv8 span{font:500 14px/1.3 Manrope,sans-serif;color:#4A5A66}'
 '.q8{font-size:clamp(23px,6.4vw,34px)!important;line-height:1.22!important}.lead8{font:800 clamp(22px,6vw,30px)/1.2 Manrope,sans-serif!important;max-width:24ch!important;color:#1C3345;opacity:1!important}'
 '.k em{display:block;margin-top:10px;padding-top:10px;border-top:1px dashed #C9BFAE;font:700 14px/1.3 Manrope,sans-serif;font-style:normal;color:#2B4E68}.sub8{margin-top:54px!important}.tapas{display:flex;gap:5px;justify-content:center;margin:20px auto 0;flex-wrap:wrap}.tapas img{width:36px;height:auto;border-radius:4px;box-shadow:0 6px 14px -6px #1C334588;transform:rotate(var(--r,0deg))}.tapas img:nth-child(odd){--r:-3deg}.tapas img:nth-child(even){--r:3deg}'
 '.s4 u{background:linear-gradient(#E7C583,#E7C583) 0 100%/0 2px no-repeat;transition:background-size .9s .4s}.p4 u{background-image:linear-gradient(#E7C583,#E7C583)}.rv8.on u,.h8 u{background-size:100% 2px}'
 '.rv8 .k,.rv8 .ico8 li,.rv8 .lin li{opacity:0;transform:translateY(16px);transition:opacity .6s,transform .6s}.rv8.on .k,.rv8.on .ico8 li,.rv8.on .lin li{opacity:1;transform:none}'
 '.on .ico8 li:nth-child(2),.on .lin li:nth-child(2),.on .k:nth-child(2){transition-delay:.1s}.on .ico8 li:nth-child(3),.on .lin li:nth-child(3){transition-delay:.2s}.on .ico8 li:nth-child(4){transition-delay:.3s}.on .ico8 li:nth-child(5){transition-delay:.4s}.on .ico8 li:nth-child(6){transition-delay:.5s}.on .ico8 li:nth-child(7){transition-delay:.6s}.on .ico8 li:nth-child(8){transition-delay:.7s}'
 '.btn{transition:transform .2s,box-shadow .2s}.btn:active{transform:scale(.97)}@media(hover:hover){.btn:hover{transform:translateY(-2px);box-shadow:0 14px 26px -14px #0007}}'
 '@supports(animation-timeline:scroll()){body:before{content:"";position:fixed;top:0;left:0;right:0;height:3px;background:#E7C583;transform-origin:0 50%;transform:scaleX(0);animation:prog linear both;animation-timeline:scroll();z-index:99}@keyframes prog{to{transform:scaleX(1)}}}'
 '@media(prefers-reduced-motion:reduce){.rv8 .k,.rv8 .ico8 li,.rv8 .lin li{opacity:1;transform:none;transition:none}.s4 u{transition:none;background-size:100% 2px}body:before{display:none}}'
 '.p4 p.tx b{color:#2B4E68;font-size:19px}.k-i{width:48px;height:48px;border-radius:14px;background:#2B4E68;color:#E7C583;display:grid;place-items:center}.k b{margin-top:14px}'
 '.ico8{list-style:none;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:30px auto 0;max-width:520px}.ico8 li{background:#FBF8F114;border:1px solid #FBF8F133;border-radius:16px;padding:16px 12px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:10px}.ico8 li span{width:46px;height:46px;border-radius:50%;background:#E7C583;color:#1C3345;display:grid;place-items:center}.ico8 li b{font:700 15px/1.3 Manrope,sans-serif;color:#FBF8F1}'
 '.h8{min-height:0!important;justify-content:flex-start!important;gap:16px!important;padding:14px 22px 48px!important}'
 '.f8{position:relative;margin:4px auto 0;width:min(56vw,236px);aspect-ratio:4/5;border-radius:28px;overflow:hidden;box-shadow:0 30px 60px -26px #000A;animation:in8 .8s both}'
 '.f8 img{width:100%;height:100%;object-fit:cover;display:block}.f8 figcaption{position:absolute;left:0;right:0;bottom:0;padding:34px 16px 14px;background:linear-gradient(transparent,#1C3345E6);font:800 16px Manrope,sans-serif;text-align:left;color:#FBF8F1}'
 '.f8 small{display:block;font:600 12px Manrope,sans-serif;color:#E7C583;margin-top:2px}'
 '.h8 .big{font-size:clamp(34px,9.6vw,62px)!important;line-height:1.04}.h8 .tx{max-width:34ch;margin-top:12px;font-size:17px}.h8 p.it{font-size:18px;margin-bottom:10px}'
 '.h8 .chips{list-style:none;padding:0;display:flex!important;flex-direction:row!important;gap:6px;justify-content:center;flex-wrap:nowrap;margin:16px auto 0!important;max-width:none;border:0;text-align:center}.chips li{border:1.5px solid #E7C58388;color:#E7C583;border-radius:99px;padding:6px 11px;font:700 12px Manrope,sans-serif;white-space:nowrap;display:block;margin:0;grid-template-columns:none}'
 '.h8 .btn{margin-top:24px}.h8 .btn{animation:pu8 2.6s 1.6s infinite}'
 '.up8{animation:up8 .7s both}.t8 .up8:nth-child(2){animation-delay:.12s}.t8 .up8:nth-child(3){animation-delay:.22s}.t8 .up8:nth-child(4){animation-delay:.3s}.t8 .up8:nth-child(5){animation-delay:.38s}.t8 .up8:nth-child(6){animation-delay:.46s}'
 '@keyframes up8{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}@keyframes in8{from{opacity:0;transform:scale(.96)}to{opacity:1;transform:none}}'
 '@keyframes pu8{0%,70%,100%{box-shadow:0 0 0 0 #E7C58300}85%{box-shadow:0 0 0 12px #E7C58333}}'
 '.s4.rv8{opacity:0;transform:translateY(26px);transition:opacity .7s,transform .7s}.s4.rv8.on{opacity:1;transform:none}'
 '.kit{display:grid;gap:12px;margin:30px auto 0;max-width:460px}.k{background:#fff;border-radius:18px;padding:18px;text-align:left;box-shadow:0 14px 30px -20px #1C334566}'
 '.k b{display:block;font:800 19px Manrope,sans-serif;color:#1C3345;margin-top:12px}.k span{display:block;font:500 15px/1.4 Manrope,sans-serif;color:#4A5A66;margin-top:4px}'
 '.k-v{background:#F4EEE3;border-radius:12px;padding:12px;display:grid;gap:7px}.k-v i{display:block;height:11px;border-radius:6px;background:#2B4E68;width:70%}.k-v i.r{background:#E7C583;margin-left:auto;width:60%}.k-v i.s{width:35%}'
 '.k-v.dots{grid-template-columns:repeat(10,1fr);gap:5px}.k-v.dots i{height:auto;aspect-ratio:1;width:auto;border-radius:50%;background:#2B4E68}.k-v.dots i:nth-child(n+4){background:#2B4E6833}'
 '@media(min-width:900px){.h8{display:grid!important;grid-template-columns:1fr 1fr;align-items:center;column-gap:56px;max-width:1080px;margin:0 auto;padding:28px 32px 70px!important}.h8>.marca4{grid-column:1/3}.f8{grid-column:2;grid-row:2;width:100%;max-width:400px;margin:0}.t8{grid-column:1;grid-row:2}.h8 .big,.h8 .tx{text-align:left;margin-left:0}.chips{justify-content:flex-start}.h8 .btn{margin-left:0}.cuenta{text-align:left}.kit{grid-template-columns:1fr 1fr;max-width:680px}}'
 '@media(prefers-reduced-motion:reduce){.up8,.f8,.h8 .btn{animation:none!important}.s4.rv8{opacity:1;transform:none;transition:none}}'
 )
CSS4 += ('.n4 .lin b{color:#E7C583}.n4 .lin,.n4 .lin li{border-color:#FBF8F133}.g4 .lin,.g4 .lin li{border-color:#FBF8F133}.g4 .lin b{color:#E7C583}.lin li b{white-space:nowrap}'
 '.vs{display:grid;grid-template-columns:1fr 26px 1fr;gap:8px;align-items:center;margin:30px auto 0;max-width:460px}'
 '.vs>div:not(.vs-f){border-radius:16px;padding:16px 10px;text-align:center}.vs small{display:block;font:800 11px Manrope,sans-serif;letter-spacing:.12em;text-transform:uppercase;margin-bottom:8px}'
 '.vs p{font:800 26px/1.05 Manrope,sans-serif;letter-spacing:-.02em;margin:0}.vs span{display:block;font:600 14px/1.3 Manrope,sans-serif;margin-top:6px}'
 '.vs-a{background:#FBF8F11A;border:1.5px dashed #FBF8F155;color:#FBF8F1}.vs-a p{opacity:.7;text-decoration:line-through;text-decoration-thickness:2px}'
 '.vs-b{background:#E7C583;color:#1C3345}.vs-b p,.vs-b span,.vs-b small{color:#1C3345!important;opacity:1}.vs-f{font:800 24px Manrope,sans-serif;color:#E7C583}'
 '.dos{display:grid;gap:10px;margin:28px auto 0;max-width:460px;text-align:left}.dos>div{border-radius:16px;padding:18px 18px 8px}.dos small{display:block;font:800 11px Manrope,sans-serif;letter-spacing:.12em;text-transform:uppercase;margin-bottom:10px}.dos ul{list-style:none;padding:0}.dos li{font:600 16px/1.35 Manrope,sans-serif;padding:0 0 12px 26px;position:relative}.dos li:before{content:"✓";position:absolute;left:0;top:0;font-weight:800}.d-a{background:#E7C583;color:#1C3345}.d-a li:before{color:#1C3345}.d-b{border:1.5px solid #E7C58399;color:#FBF8F1}.d-b small{color:#E7C583}.d-b li:before{color:#E7C583}.hero.h4 .tx{max-width:34ch}.hero.h4{padding-top:26px}')
arma(dict(hero=HERO_B2C, css=CSS4, prueba='', mas=MAS_B2C, corta=True,
    ruta='enero-cobrado', cal='xOi4KZWqWXpIxv6EQCtd',
    titulo='Que tu consulta cobre sin depender de tus horas',
    desc='Para profesionales con la agenda llena que llegaron al techo de sus horas. Llamada de 30 minutos, sin costo. Cupos limitados.',
    h1='', bajada='', guia='', boton='Reservar mi llamada', pasos_t='', pasos=[], micro='',
    fecha='Llamadas hasta el jueves 17 de diciembre. Después no tomo clientes nuevos hasta abril.',
    sub='Son 30 minutos por videollamada, sin costo. Trabajamos sobre tu propia consulta.',
    casos='Con quienes <em>ya trabajé.</em>',
    faq=[('¿Qué es un «programa»?', 'En vez de cobrar sesión por sesión, ofreces un proceso completo de varias semanas, con un resultado claro y un solo pago. Así tu ingreso deja de depender de cuántas sesiones das por semana.'),
         ('¿Qué pasa en la llamada?', 'Son 30 minutos, tú y yo, por videollamada. Armamos tu programa, escribimos el mensaje para ofrecerlo y elegimos a tus primeros 10 consultantes. Lo que armamos es tuyo, sigamos juntos o no.'),
         ('¿Tengo que enviar algo en la llamada?', 'No. El envío es opcional. Si quieres, lo hacemos ahí mismo. Escribimos solo a consultantes con quienes ya tienes vínculo, uno por uno y con tu criterio profesional.'),
         ('¿Qué es Enero cobrado?', 'Es lo que viene después, si quieres seguir: dos días de trabajo conmigo, el 16 y 17 de diciembre. Queda tu programa completo, tu página con el cobro y tus mensajes enviados, con las respuestas ya armadas. No es un curso: no te llevas tareas.'),
         ('¿Cuánto cuesta?', 'La llamada es sin costo. El valor de Enero cobrado te lo digo en la llamada, cuando conozco tu caso y sé si te sirve. Se paga en dos partes, y la segunda después de que funcionó.'),
         ('¿Para quién no es?', 'Para quien recién empieza o todavía busca sus primeros consultantes, ni para quien busca un curso para ver más adelante. Es para profesionales que ya tienen la agenda ocupada y quieren dejar de depender de sus horas.')],
    cierre='Enero se prepara <em style="color:var(--oro)">en diciembre.</em>',
    legal='Servicio de armado y acompañamiento en negocios para profesionales independientes de la salud.'))

arma(dict(hero=HERO_B2B, css=CSS4, corta=True, mas=MAS_B2B,
    ruta='programa-de-tu-centro', cal='tkpCZBdxgaSeP5Y4oJPr', sin_wa=True,
    titulo='Un ingreso mensual para tu centro que no depende del turno de cada día',
    desc='Para centros de salud y bienestar integral con 5 profesionales o más. Armamos la suscripción mensual de tu centro en una llamada de 20 minutos, sin costo. Cupos limitados.',
    h1='', bajada='', guia='', boton='Reservar la llamada de mi centro', pasos_t='', pasos=[], micro='',
    fecha='Llamadas hasta el jueves 17 de diciembre. Después no tomo centros nuevos hasta abril.',
    sub='Son 20 minutos por videollamada, sin costo. Con los números de tu centro.',
    casos='Con quienes <em>ya trabajé.</em>',
    faq=[('¿Qué es una suscripción mensual?', 'Un programa grupal online que da uno de tus profesionales y que el centro cobra cada mes, directo. Sirve para quienes hoy esperan turno o ya terminaron su plan. El ingreso deja de depender de que haya un turno libre.'),
         ('¿Qué pasa antes de la llamada?', 'Apenas reservas te aparece un formulario corto. Con lo que me cuentas preparo la suscripción de tu centro y te la entrego en la llamada de 20 minutos.'),
         ('¿Qué pasa en la llamada?', 'Te la muestro, la explico y la conversamos. Después decides si seguimos trabajando juntos. Sin compromiso. Lo que armamos es del centro, sigamos juntos o no. Si decide un socio, súmalo.'),
         ('¿Qué tiene que hacer mi equipo?', 'Poner una hora por semana de un profesional. El programa, la página con el cobro, la app con la marca del centro y los mensajes los armo yo.'),
         ('¿Hay que prepararlo con tiempo?', 'No. Lo dejo listo en privado. Lo revisan tranquilos y lo lanzan cuando quieran en enero.'),
         ('¿Reemplaza la atención individual?', 'No. Acompaña a quien espera turno o a quien ya terminó. No promete resultados clínicos.'),
         ('¿Cuánto cuesta?', 'La llamada es sin costo. El valor del programa depende del tamaño del centro y te lo digo en la llamada, con los números de ustedes.')],
    cierre='Que cada ingreso de tu centro no dependa <em style="color:var(--oro)">de un turno.</em>',
    legal='Servicio de armado de programas grupales para centros de salud y bienestar.'))

# Versión 5: los testimonios en video suben arriba del calendario.
import re as _re
for _r in ('enero-cobrado', 'programa-de-tu-centro'):
    _p = 'fijas/%s.html' % _r; _h = open(_p, encoding='utf-8').read()
    _m = _re.search(r'<section class="casos".*?</section>', _h, flags=_re.S)
    _a = _h.find('<section class="agenda"')
    if _m and _a > -1 and _m.start() > _a:
        _h = _h[:_a] + _m.group(0) + _h[_a:_m.start()] + _h[_m.end():]
    _h = _h.replace('</head>', '<link rel="preload" as="image" href="' + (FOTO_C if _r == 'programa-de-tu-centro' else FOTO8) + '" fetchpriority="high"></head>', 1)
    _h = _h.replace('Pacientes', 'Consultantes').replace('pacientes', 'consultantes').replace('Paciente', 'Consultante').replace('paciente', 'consultante')
    _h = _h.replace('<link rel="preconnect" href="https://fast.wistia.com" crossorigin>', '<link rel="preconnect" href="https://api.leadconnectorhq.com"><link rel="preconnect" href="https://link.msgsndr.com"><link rel="preconnect" href="https://cdn.jsdelivr.net">')
    open(_p, 'w', encoding='utf-8').write(_h)

# 12 dic 2026: /enero-cobrado y /programa-de-tu-centro ahora salen de landing_corta.py (página corta con video y formulario por pasos).
import landing_corta as _lc
for _ruta, _o in _lc.PAGINAS.items():
    _lc.arma(_ruta, _o)
