"""Genera public/index.html (la web de Netlify) a partir de src/.

src/pagina.html  -> la página, idéntica a la del artefacto de Claude.
src/netlify.html -> lo que la página necesita fuera de Claude: guardado en
                    Supabase (tabla azafran_docs) y Google Calendar con la
                    cuenta de Google del usuario.
"""
import pathlib
root = pathlib.Path(__file__).parent
page = (root / 'src/pagina.html').read_text(encoding='utf8')
shim = (root / 'src/netlify.html').read_text(encoding='utf8')
i = page.index('<script')
out = ('<!DOCTYPE html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n'
       '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
       + page[:i] + shim + page[i:] + '\n</html>\n')
(root / 'public').mkdir(exist_ok=True)
(root / 'public/index.html').write_text(out, encoding='utf8')
print('public/index.html', len(out), 'bytes')
