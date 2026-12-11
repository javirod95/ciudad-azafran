# Ciudad Azafrán

Menú semanal (sincronizado con el calendario «Comidas» de Google), recetas de casa con sus ingredientes, lista de ingredientes de la semana y recomendaciones de Cookidoo.

- `src/pagina.html`: la página. Es la misma que el artefacto de Claude.
- `src/netlify.html`: guardado en Supabase y conexión con Google Calendar para la versión web.
- `public/index.html`: lo que publica Netlify. Se genera con `python3 build.py`; no se edita a mano.
- `data/ingredientes-cookidoo.txt`: ingredientes de las 202 recomendaciones, tal como salen en Cookidoo.

## Datos

Supabase (proyecto `ciudad-verde`), tabla `azafran_docs`: una fila por documento, con `path` y `data` (jsonb). Solo el dueño de la fila puede leerla o cambiarla.

| path | contenido |
|---|---|
| `menu/plan` | `{anchor, cells: {Lunes: {comida, cena}, …}, ideas}` |
| `menu/sync` | `{calId, ev: {"AAAA-MM-DD\|comida": {id, s}}}` eventos creados en Google Calendar |
| `menu/compra` | `{anchor, hecho: {ingrediente: true}}` |
| `recetas/<id>` | `{nombre, thermomix, ingredientes: [], creado}` |
| `marcas/r<id Cookidoo>` | `{comida, cena, ato, del}` |

## Google Calendar

`GOOGLE_CLIENT_ID` en `src/netlify.html`: ID de cliente OAuth (Aplicación web) con la dirección de Netlify como origen autorizado.
