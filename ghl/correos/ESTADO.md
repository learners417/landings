# Correos del low ticket · diseño marca v3 · estado al 4 dic 2026

**Diseño aprobado por Javo el 4 dic** (hoja `E:\Dev\landings\_qa\hoja-correos.jpg`). Subido a `main` (commit 03de135).
**En GHL:** solo «Tu hora real» usa ya el diseño nuevo; los otros 12 correos siguen con el anterior.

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

## Falta
1. **`h-phr` ya está en el flujo «Herramientas · entrega»** (4 dic, con el sí de Javo): acción en «Seleccione la plantilla
   existente», sin «Sincronizar ediciones»; asunto, preencabezado y remitente iguales; flujo guardado y publicado,
   comprobado al recargar. **Envío real del flujo probado el 4 dic** (API `POST /contacts/{id}/workflow/{flujo}` con el
   campo «Herramienta» = phr en el contacto personal de Javo, vaciado después): entregado, diseño completo, nombre
   rellenado. GHL lo muestra con remitente `javo@tuclinica.digital` aunque la acción tiene el de notificaciones.
   Para volver atrás: «Redacción rápida» y el cuerpo de la copia. Sin comprobar si un cambio posterior en la plantilla llega a la acción sin elegirla de nuevo.
2. Envío de prueba de `h-phr` **enviado el 4 dic** a la dirección personal que dio Javo; GHL lo marca «delivered».
   Javo la vio en su correo: «Se ve bien». Salió por API (`POST /conversations/messages`, `Version: 2021-04-15`) y GHL puso de
   remitente `javo@tuclinica.digital`, no el de los flujos. El correo de trabajo de Javo está marcado como inválido
   en GHL (sus envíos fallan desde al menos el 15 nov).
3. **Frase de `h-recursos` decidida el 4 dic: sin el vivo** («las seis herramientas y mis avisos, en un solo lugar»), como en
   GHL. La vista previa del flujo, que aún dice «Los jueves a las 19:00, en vivo», pasa a «Las seis herramientas y mis avisos,
   en un solo lugar.» al cargar el correo. El cambio vive en `CAMBIOS` de `armar.py`.
   **4 dic ~16:40 ART:** ya existen en GHL 10 plantillas «(marca v3)» (las 5 herramientas restantes y las 5 de lista de
   espera), con texto y links idénticos a `html/`. Faltan `h-recursos` y `obra-entrega`, y enchufarlas en sus flujos.
4. Con su sí, los otros 12, uno por uno, sin tocar asunto, remitente ni lógica. En `obra-entrega` el link de Drive se
   toma del correo actual de GHL y nunca se escribe en el repo ni en archivos. Ojo: una plantilla con ese link tiene
   `previewUrl` abierta; decidirlo con Javo antes de crearla.
5. Sin ver: Gmail, Apple Mail y Outlook reales.

## Cómo se copia el código en el constructor
Abrir el correo, agrandar el panel, bajar, botón `</>`, `ctrl+a`, `ctrl+c`, cerrar con «Cancelar» (los dos). Cada flujo
tarda 2 a 3 minutos en cargar.

## Visto por Javo al aprobar (sigue así)
- La entrega muestra las tapas nuevas, pero los PDF de la carpeta de Drive todavía tienen las viejas.
- Héroe descapado: se usa la tapa del tomo 1 (como en las páginas), y dice «Tomo 1 de 3».
- No se tocaron «Lectores · 10 días» (`d0` a `d9`) ni los correos de después del 97: siguen con el diseño anterior.
