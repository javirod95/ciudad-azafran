# Notas para Claude

- Edita `src/pagina.html` y `src/netlify.html`, luego ejecuta `python3 build.py` y sube también `public/index.html`. Netlify publica `public/` sin paso de compilación.
- `src/pagina.html` usa `window.claude.use('db')` y `use('mcp')`. En Claude los da el artefacto; en Netlify los imita `src/netlify.html` (Supabase + API de Google Calendar). Mantén esa interfaz para que la misma página sirva en los dos sitios.
- Artefacto de Claude con la misma página: slug `f6f74c24-1fe3-4d2c-b105-17f095dc3f07`. Ojo: sus datos están en el guardado del artefacto, no en Supabase; la versión buena de los datos es Supabase.
- Supabase: proyecto `ciudad-verde` (`uglakfpaqucjuxhydqwf`), tabla `azafran_docs` con RLS por `user_id`.
- Todo en español. Probar en móvil (≤ 700 px la tabla del menú pasa a vertical).
