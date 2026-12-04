# Correos del low ticket · diseño marca v3 · estado al 4 dic 2026

**Diseño aprobado por Javo el 4 dic** (hoja `E:\Dev\landings\_qa\hoja-correos.jpg`). Subido a `main` (commit 03de135).
**En GHL:** 11 correos ya usan el diseño nuevo (6 de herramientas y 5 de lista de espera). Faltan `h-recursos` y
`obra-entrega`.

## Hecho
- 13 correos con la plantilla nueva en `ghl/correos/html/`: `obra-entrega`, 7 `h-*`, 5 `e-*`. El diseño anterior está en
  el commit 405bd24.
- Texto, links y campos de GHL iguales a los anteriores (lo comprueba `armar.py` en cada armado). El marcador del link
  de Drive se conserva; el link real vive solo en GHL.
- Plantilla: `ghl/correos/plantilla-correo.html`. Armado: `python -X utf8 ghl/correos/armar.py`.
- Imágenes (JPG y PNG): `imgs/correo/`, con `python -X utf8 ghl/correos/imagenes.py`. Los correos las toman de la
  biblioteca de medios de GHL (carpeta «Correos low ticket v3»): `python -X utf8 ghl/correos/subir-imagenes.py` las
  sube y anota las direcciones en `imagenes-ghl.json`, que lee `armar.py`.
- Hoja: `node _qa/capturas-correo.mjs` y `python -X utf8 _qa/hoja-correo.py` (celular 390 px, claro y oscuro).

## Decisiones de diseño (cambiar en `armar.py`)
- El asunto va de título (Literata). Es lo único visible que se suma, junto con la firma «JAVO KATZ» al pie.
  El «Javo» de cada correo queda igual.
- Color por correo: lago (entrega, hora real, precios, impostor, comunidad, mastermind), montaña (5 mensajes,
  protocolo), río (checklist), Héroe (Clínica del Líder, trilogía), Libertades (materias, intangibles).
- El primer link es el botón; los demás quedan como link de texto.
- Se unen con espacio duro el número y su unidad y las dos últimas palabras de cada párrafo.
- Sin textura de grano en el fondo: con el modo oscuro de Gmail el texto puede quedar ilegible sobre una imagen.

## Probado en GHL el 4 dic (sin guardar nada)
- **«Redacción rápida» rompe el diseño** (probado con `h-phr`): borra `<head>`, `<style>`, el modo oscuro, las letras web
  y el código de Outlook; deja todo en negrita, links azules y el botón ilegible. Comparación:
  `E:\Dev\landings\_qa\comparacion-h-phr-ghl.png`. La acción se canceló y quedó como estaba.
- **Copia de los 13 cuerpos actuales:** `E:\Dev\respaldo-correos-ghl-2026-12-04\` (fuera del repo, link de Drive tapado).
- Texto y links de GHL iguales a los nuevos en 11. `obra-entrega`: solo el link de Drive (esperado).
- **`h-recursos` difiere:** GHL dice «las seis herramientas y mis avisos, en un solo lugar»; el nuevo dice «…el aula y el
  vivo de los jueves a las 19:00…». Preguntar a Javo antes de pegar (la vista previa en GHL aún dice «Los jueves a las
  19:00, en vivo»).
- **Imágenes: resuelto el 4 dic** con el sí de Javo. jsDelivr daba 403 a ratos (el repo pesa más de 50 MB), así que
  las 13 se subieron a GHL y respondieron 13 de 13, iguales al archivo local. La plantilla de «Tu hora real» ya usa
  esas direcciones.

## La plantilla de código sí respeta el diseño (4 dic, con el sí de Javo)
- Creada en GHL: **«Herramientas · Tu hora real (marca v3)»**, id `6b1301658a683cd754c9ed17`. No está puesta en ningún
  flujo.
- Conserva `<head>`, `<style>`, modo oscuro, letras web y tablas. GHL solo suma arreglos de color de links para Outlook.
  Captura local igual a la aprobada: `E:\Dev\landings\_qa\comparacion-h-phr-plantilla.png`.
- Se crea por API con la clave del `.env`, sin Chrome (cabecera `Version: 2021-07-28`):
  `POST /emails/builder` `{locationId, type:"html", title, name}` y después `POST /emails/builder/data`
  `{locationId, templateId, updatedBy, dnd:{elements:[],attrs:{},templateSettings:{}}, html, editorType:"html"}`.
  Se relee con el `previewUrl` de `GET /emails/builder?locationId=…`.

## Hecho en los flujos (4 dic, con el sí de Javo)
- Además de `h-phr`: `h-guiadeprecios`, `h-impostor`, `h-generador-caja`, `h-creatuprotocolo`, `h-automatizar`
  («Herramientas · entrega») y las 5 `e-*` («Lista de espera · primer correo»). Cada una en «Seleccione la plantilla
  existente», sin «Sincronizar ediciones»; asunto, preencabezado y remitente sin tocar; los dos flujos guardados,
  publicados y **revisados los 10 recargando la página** (cada acción muestra su plantilla vinculada).
- Plantillas en Marketing → Correos: «Herramientas · <asunto> (marca v3)» y «Lista de espera · <lista> (marca v3)».
  Las de espera comparten asunto, así que se nombran por la lista (se renombra con `PATCH /emails/builder/{id}`).
- **Envío real de `h-phr` probado:** entregado, diseño completo, nombre rellenado (API
  `POST /contacts/{id}/workflow/{flujo}` con «Herramienta» = phr en el contacto personal de Javo, vaciado después).
  GHL lo muestra con remitente `javo@tuclinica.digital` aunque la acción tiene el de notificaciones. Javo ya había
  visto bien en su correo el envío de prueba anterior.
- Para volver atrás: en la acción, «Redacción rápida» y el cuerpo de la copia.

## Falta
1. `h-recursos`: **frase decidida el 4 dic: sin el vivo** («las seis herramientas y mis avisos, en un solo lugar»), como
   en GHL; el cambio vive en `CAMBIOS` de `armar.py`. Plantilla creada con el sí de Javo: «Herramientas · Ya estás
   adentro (marca v3)», id `6b131f70b4829ec8183a68ed`, texto y links iguales a `html/`. Falta ponerla en el flujo y
   cambiar ahí la vista previa («Los jueves a las 19:00, en vivo») por «Las seis herramientas y mis avisos, en un solo lugar.»
2. `obra-entrega`: el link de Drive se toma del correo actual de GHL y nunca se escribe en el repo ni en archivos. Ojo:
   una plantilla con ese link tiene `previewUrl` abierta; decidirlo con Javo antes de crearla.
3. Sin ver: Apple Mail y Outlook. Los 10 nuevos no se probaron con un envío real.
4. Sin comprobar si un cambio posterior en una plantilla llega a la acción sin elegirla de nuevo.

## Cómo se copia el código en el constructor
Abrir el correo, agrandar el panel, bajar, botón `</>`, `ctrl+a`, `ctrl+c`, cerrar con «Cancelar» (los dos). Cada flujo
tarda 2 a 3 minutos en cargar.

## Visto por Javo al aprobar (sigue así)
- La entrega muestra las tapas nuevas, pero los PDF de la carpeta de Drive todavía tienen las viejas.
- Héroe descapado: se usa la tapa del tomo 1 (como en las páginas), y dice «Tomo 1 de 3».
- No se tocaron «Lectores · 10 días» (`d0` a `d9`) ni los correos de después del 97: siguen con el diseño anterior.
