"""Sube imgs/correo/ a la biblioteca de medios de GHL y anota las direcciones en imagenes-ghl.json.
La clave se lee del .env de tcd1 y no se imprime. Salta lo que ya está anotado con el mismo contenido."""
import hashlib, json, mimetypes, time, urllib.error, urllib.request, uuid
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ORIGEN = AQUI.parents[1] / 'imgs' / 'correo'
MAPA = AQUI / 'imagenes-ghl.json'
LOC = 'SImzaMApYvtVV8UzvlgD'
CARPETA = 'Correos low ticket v3'
CLAVE = next(l.split('=', 1)[1].strip().strip('"\'')
             for l in Path('E:/Dev/tcd1/.env').read_text(encoding='utf-8', errors='ignore').splitlines()
             if l.startswith('GOHIGHLEVEL_API_KEY'))


def api(metodo, ruta, datos=None, tipo='application/json'):
    req = urllib.request.Request('https://services.leadconnectorhq.com' + ruta, data=datos, method=metodo, headers={
        'Authorization': 'Bearer ' + CLAVE, 'Version': '2021-07-28', 'Accept': 'application/json',
        'Content-Type': tipo, 'User-Agent': 'tcd-script/1.0'})
    try:
        return json.load(urllib.request.urlopen(req, timeout=90))
    except urllib.error.HTTPError as e:
        raise SystemExit('HTTP %s %s %s: %s' % (e.code, metodo, ruta.split('?')[0], e.read()[:300].decode('utf-8', 'replace')))


def multipart(campos, archivo):
    b = uuid.uuid4().hex
    c = b''.join(('--%s\r\nContent-Disposition: form-data; name="%s"\r\n\r\n%s\r\n' % (b, k, v)).encode() for k, v in campos.items())
    c += ('--%s\r\nContent-Disposition: form-data; name="file"; filename="%s"\r\nContent-Type: %s\r\n\r\n'
          % (b, archivo.name, mimetypes.guess_type(archivo.name)[0])).encode()
    return c + archivo.read_bytes() + ('\r\n--%s--\r\n' % b).encode(), 'multipart/form-data; boundary=' + b


def main():
    mapa = json.loads(MAPA.read_text(encoding='utf-8')) if MAPA.exists() else {}
    carpeta = mapa.get('_carpeta')
    if not carpeta:
        r = api('POST', '/medias/folder', json.dumps({'altId': LOC, 'altType': 'location', 'name': CARPETA}).encode())
        carpeta = r.get('_id') or r.get('id') or (r.get('folder') or {}).get('_id')
        mapa['_carpeta'] = carpeta
        MAPA.write_text(json.dumps(mapa, indent=1), encoding='utf-8')
    nuevas = 0
    for f in sorted(ORIGEN.glob('*.[jp][pn]g')):
        huella = hashlib.sha1(f.read_bytes()).hexdigest()[:12]
        if mapa.get(f.name, {}).get('huella') == huella:
            continue
        campos = {'hosted': 'false', 'name': f.name}
        if carpeta:
            campos['parentId'] = carpeta
        cuerpo, tipo = multipart(campos, f)
        r = api('POST', '/medias/upload-file', cuerpo, tipo)
        mapa[f.name] = {'url': r['url'], 'id': r.get('fileId'), 'huella': huella}
        MAPA.write_text(json.dumps(mapa, indent=1), encoding='utf-8')
        nuevas += 1
        time.sleep(0.5)
    mal = []
    for k, v in mapa.items():
        if k.startswith('_'):
            continue
        r = urllib.request.urlopen(urllib.request.Request(v['url'], headers={'User-Agent': 'Mozilla/5.0'}), timeout=60)
        igual = r.read() == (ORIGEN / k).read_bytes()
        if r.status != 200 or not r.headers.get('Content-Type', '').startswith('image/'):
            mal.append(k)
        elif not igual:
            print('  aviso: %s se sirve distinto del archivo local' % k)
    print('subidas: %d | en el mapa: %d | carpeta: %s | no cargan: %s'
          % (nuevas, len([k for k in mapa if not k.startswith('_')]), carpeta, mal or 'ninguna'))
    print('ejemplo:', next(v['url'] for k, v in mapa.items() if not k.startswith('_')))


main()
