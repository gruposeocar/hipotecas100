#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comprueba el sitio generado antes de publicarlo.

Revisa enlaces internos rotos, títulos y descripciones fuera de rango,
páginas sin H1, canónicas duplicadas y marcas pendientes de rellenar.
Sale con código 1 si encuentra algo que impida publicar.
"""
import re, sys
from pathlib import Path

DIST = Path(__file__).parent.parent / 'dist'
errores, avisos = [], []

if not DIST.exists():
    print('No existe dist/. Ejecuta antes:  python3 build.py')
    sys.exit(1)

paginas = sorted(DIST.rglob('index.html'))
rutas = {('/' + str(p.parent.relative_to(DIST)).replace('\\', '/') + '/').replace('/./', '/')
         for p in paginas}
rutas.add('/')

canonicas, titulos = {}, {}

for f in paginas:
    ruta = ('/' + str(f.parent.relative_to(DIST)).replace('\\', '/') + '/').replace('/./', '/')
    doc = f.read_text(encoding='utf-8')

    # H1
    h1 = re.findall(r'<h1[^>]*>(.*?)</h1>', doc, flags=re.S)
    if len(h1) != 1:
        errores.append(f'{ruta} tiene {len(h1)} etiquetas H1 (debe haber exactamente una)')

    # title
    m = re.search(r'<title>(.*?)</title>', doc, flags=re.S)
    t = m.group(1) if m else ''
    if not t:
        errores.append(f'{ruta} no tiene título')
    elif len(t) > 65:
        avisos.append(f'{ruta} título de {len(t)} caracteres (se corta hacia los 60)')
    if t in titulos:
        errores.append(f'{ruta} repite el título de {titulos[t]}')
    titulos[t] = ruta

    # description
    m = re.search(r'<meta name="description" content="(.*?)">', doc, flags=re.S)
    d = m.group(1) if m else ''
    if not d:
        errores.append(f'{ruta} no tiene meta description')
    elif not (110 <= len(d) <= 175):
        avisos.append(f'{ruta} description de {len(d)} caracteres (conviene entre 110 y 175)')

    # canónica
    m = re.search(r'<link rel="canonical" href="(.*?)">', doc)
    if not m:
        errores.append(f'{ruta} no tiene canónica')
    else:
        c = m.group(1)
        if c in canonicas:
            errores.append(f'{ruta} repite la canónica de {canonicas[c]}')
        canonicas[c] = ruta

    # pendientes
    if 'POR RELLENAR' in doc:
        avisos.append(f'{ruta} contiene marcas pendientes de rellenar')

    # enlaces internos
    for href in re.findall(r'href="(/[^"#?]*)"', doc):
        if href.startswith(('/css/', '/js/', '/fonts/', '/img/')) or href.endswith(
                ('.xml', '.txt', '.svg', '.png', '.php', '.ico')):
            continue
        destino = href if href.endswith('/') else href + '/'
        if destino not in rutas:
            errores.append(f'{ruta} enlaza a {href}, que no existe')

# sitemap
sm = DIST / 'sitemap.xml'
if not sm.exists():
    errores.append('Falta sitemap.xml')
else:
    locs = re.findall(r'<loc>(.*?)</loc>', sm.read_text(encoding='utf-8'))
    if len(locs) != len(paginas):   # el 404 se escribe suelto, no como index.html
        avisos.append(f'El sitemap tiene {len(locs)} URL y hay {len(paginas)} páginas')

print(f'Páginas comprobadas: {len(paginas)}')
for a in sorted(set(avisos)):
    print(f'  aviso   · {a}')
for e in sorted(set(errores)):
    print(f'  ERROR   · {e}')

if errores:
    print(f'\n{len(set(errores))} errores. No conviene publicar así.')
    sys.exit(1)
print('\nTodo correcto.' + (f' {len(set(avisos))} avisos sin importancia.' if avisos else ''))
