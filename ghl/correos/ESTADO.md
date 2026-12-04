# Correos del low ticket · diseño marca v3 · estado al 4 dic 2026

**Diseño aprobado por Javo el 4 dic** (hoja `E:\Dev\landings\_qa\hoja-correos.jpg`). Subido a `main` (commit 03de135).
**En GHL:** los 13 correos ya usan el diseño nuevo (entrega, 7 de herramientas y 5 de lista de espera).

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
- **`h-recursos` difería** («mis avisos» en GHL, «el vivo de los jueves» en el armado). Javo eligió la de hoy de GHL;
  el cambio está en `CAMBIOS` de `armar.py`.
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
- `h-recursos` («Herramientas · Ya estás adentro (marca v3)») puesto después y revisado recargando. Asunto,
  preencabezado y remitente sin tocar: el preencabezado todavía dice «Los jueves a las 19:00, en vivo.».
- `obra-entrega`, con el sí de Javo: plantilla «Entrega · Tus 8 libros (marca v3)» puesta en «Tu nuevo precio · entrega»
  y revisada recargando. El link de Drive se pasó del correo anterior a la plantilla solo en memoria; no está en el
  repo ni en archivos. La plantilla tiene `previewUrl` abierta (Javo lo aceptó). Si cambia la carpeta, cambiar la
  plantilla y volver a elegirla en la acción. Asunto, preencabezado y remitente sin tocar.
- Prueba de la entrega (4 dic, por la API de conversaciones, sin el flujo): Javo la recibió y confirmó que «Abrir mis 8
  libros» abre la carpeta. Para repetirla no inscribir un contacto en ese flujo: da el alta, avisa al equipo y etiqueta.
- Plantillas en Marketing → Correos: «Herramientas · <asunto> (marca v3)» y «Lista de espera · <lista> (marca v3)».
  Las de espera comparten asunto, así que se nombran por la lista (se renombra con `PATCH /emails/builder/{id}`).
- **Envío real de `h-phr` probado:** entregado, diseño completo, nombre rellenado (API
  `POST /contacts/{id}/workflow/{flujo}` con «Herramienta» = phr en el contacto personal de Javo, vaciado después).
  GHL lo muestra con remitente `javo@tuclinica.digital` aunque la acción tiene el de notificaciones. Javo ya había
  visto bien en su correo el envío de prueba anterior.
- Para volver atrás: en la acción, «Redacción rápida» y el cuerpo de la copia.

## Falta
1. Preencabezado de «Ya estás adentro» («Herramientas · entrega», paso del mismo nombre): sigue «Los jueves a las 19:00,
   en vivo.». Javo aprobó el 4 dic cambiarlo por «Las seis herramientas y mis avisos.»; no se llegó a hacer porque
   Chrome dejó de responder. No se tocó nada.
2. Sin ver: Apple Mail y Outlook. De los puestos, solo `h-phr` se probó con un envío real.
3. Sin comprobar si un cambio posterior en una plantilla llega a la acción sin elegirla de nuevo.

## Cómo se copia el código en el constructor
Abrir el correo, agrandar el panel, bajar, botón `</>`, `ctrl+a`, `ctrl+c`, cerrar con «Cancelar» (los dos). Cada flujo
tarda 2 a 3 minutos en cargar.

## Visto por Javo al aprobar (sigue así)
- La entrega muestra las tapas nuevas, pero los PDF de la carpeta de Drive todavía tienen las viejas.
- Héroe descapado: se usa la tapa del tomo 1 (como en las páginas), y dice «Tomo 1 de 3».
- No se tocaron «Lectores · 10 días» (`d0` a `d9`) ni los correos de después del 97: siguen con el diseño anterior.
