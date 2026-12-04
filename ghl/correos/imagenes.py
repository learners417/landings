# Imágenes de los correos: tapas finales (JPG) y medallones (PNG con transparencia).
# Outlook no muestra WebP. Uso: python -X utf8 ghl/correos/imagenes.py
import os
from PIL import Image

KIT = 'E:/Videos/contenidos/kit-contenido/'
SALE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'imgs', 'correo')
os.makedirs(SALE, exist_ok=True)

# Mismas tapas que imgs/tapas4 (ver organico.py)
TAPAS = {'sanadores': '01-Sanadores-Libres', 'lago': '02-Lo-que-el-lago-te-ensena',
         'montana': '03-Lo-que-la-montana-te-ensena', 'viento': '04-Lo-que-el-viento-te-ensena',
         'rio': '05-Lo-que-el-rio-te-ensena', 'bosque': '06-Lo-que-el-bosque-te-ensena',
         'heroe': '07-Heroe-descapado-tomo-1', 'libertades': '08-Las-7-libertades-fundamentales'}
MEDALLONES = ['rana', 'montana', 'rio', 'fogon', 'cumbre']

total = []
for corto, nombre in TAPAS.items():
    im = Image.open(KIT + 'tapas-finales/%s_frente.jpg' % nombre).convert('RGB')
    im = im.resize((360, round(im.height * 360 / im.width)), Image.LANCZOS)
    ruta = os.path.join(SALE, 'tapa-%s.jpg' % corto)
    im.save(ruta, 'JPEG', quality=82, optimize=True, progressive=True)
    total.append((os.path.basename(ruta), os.path.getsize(ruta) // 1024))
for nombre in MEDALLONES:
    im = Image.open(KIT + 'organico/medallones/%s.png' % nombre).convert('RGBA').resize((336, 336), Image.LANCZOS)
    ruta = os.path.join(SALE, 'medallon-%s.png' % nombre)
    im.quantize(256, method=Image.FASTOCTREE, dither=Image.FLOYDSTEINBERG).save(ruta, 'PNG', optimize=True)
    total.append((os.path.basename(ruta), os.path.getsize(ruta) // 1024))
print(len(total), 'imagenes,', sum(k for _, k in total), 'KB;', 'mayor:', max(total, key=lambda x: x[1]))
