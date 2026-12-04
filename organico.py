"""Piel orgánica (dic 2026): pasa al repo las tapas finales v4 y los dibujos orgánicos del kit de marca.
Uso: python organico.py   (lee E:/Videos/contenidos/kit-contenido, escribe imgs/tapas4 e imgs/organico)"""
import os, sys
from PIL import Image
KIT = 'E:/Videos/contenidos/kit-contenido/'
AQUI = os.path.dirname(os.path.abspath(__file__))
TAPAS = {'sanadores': '01-Sanadores-Libres', 'lago': '02-Lo-que-el-lago-te-ensena', 'montana': '03-Lo-que-la-montana-te-ensena',
         'viento': '04-Lo-que-el-viento-te-ensena', 'rio': '05-Lo-que-el-rio-te-ensena', 'bosque': '06-Lo-que-el-bosque-te-ensena',
         'heroe': '07-Heroe-descapado-tomo-1', 'libertades': '08-Las-7-libertades-fundamentales'}
def guarda(im, ruta, q=82):
    os.makedirs(os.path.dirname(ruta), exist_ok=True); im.save(ruta, 'WEBP', quality=q, method=6); return os.path.getsize(ruta) // 1024
res = []
for k, n in TAPAS.items():   # la tapa entera, sin recortar: cada libro conserva su proporción
    im = Image.open(KIT + 'tapas-finales/%s_frente.jpg' % n).convert('RGB')
    for alto, suf in ((510, ''), (720, '-grande'), (360, '-chica')):   # los mismos nombres y altos que imgs/tapas: el armado solo cambia la carpeta
        t = im.resize((round(im.width * alto / im.height), alto), Image.LANCZOS)
        res.append('%s%s %dx%d %dKB' % (k, suf, t.width, t.height, guarda(t, '%s/imgs/tapas4/%s%s.webp' % (AQUI, k, suf))))
    print('  --ar %s: %.4f' % (k, im.width / im.height))
for n in sorted(os.listdir(KIT + 'organico/medallones')):   # medallones redondos, con transparencia
    im = Image.open(KIT + 'organico/medallones/' + n).convert('RGBA')
    res.append('%s %dKB' % (n[:-4], guarda(im.resize((480, 480), Image.LANCZOS), '%s/imgs/organico/%s.webp' % (AQUI, n[:-4]), 86)))
im = Image.open(KIT + 'organico/logo/emblema-redondo.png').convert('RGBA')
res.append('logo %dKB' % guarda(im.resize((320, 320), Image.LANCZOS), AQUI + '/imgs/organico/logo.webp', 88))
print(' · '.join(res))
# dónde cae cada nivel en el medallón de las siete capas (para los botones invisibles de la obra)
im = Image.open(KIT + 'organico/medallones/capas.png').convert('RGBA'); w, h = im.size
tok = {'heroe': (186, 112, 80), 'bosque': (57, 76, 57), 'montana': (165, 92, 50), 'rio': (125, 158, 151), 'viento': (195, 142, 66),
       'sanadores': (55, 70, 62), 'lago': (56, 85, 101), 'papel': (245, 230, 204), 'casa': (58, 68, 74)}
prev = None
for y in range(0, h, 3):
    px = [im.getpixel((x, y)) for x in range(w // 2 - 6, w // 2 + 6)]
    if sum(p[3] for p in px) / len(px) < 128: k = 'fuera'
    else:
        p = tuple(sum(c[i] for c in px) // len(px) for i in range(3)); k = min(tok, key=lambda t: sum((a - b) ** 2 for a, b in zip(tok[t], p)))
    if k != prev: print('  capas %5.1f%% %s' % (y / h * 100, k)); prev = k
