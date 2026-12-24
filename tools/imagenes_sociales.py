#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera la imagen que se ve al compartir cada página en WhatsApp, X o LinkedIn.

No es una imagen decorativa: lleva el dato que la página contiene, porque es
lo que hace que alguien abra el enlace. En las del euríbor, el valor del mes;
en las de banco, el tipo; en el resto, el titular.

Las imágenes se escriben en static/img/og/, así que entran en el build normal.
"""
import hashlib, re, sys
from pathlib import Path

# cairo solo hace falta para DIBUJAR. build.py importa de aqui unicamente
# nombre_de(), que es hashlib y poco mas, y en GitHub Actions no hay cairo
# instalado: si se importara arriba, el despliegue entero se caeria por una
# dependencia que ese paso no usa.
try:
    import cairocffi as cairo
except ImportError:
    cairo = None


def _exigir_cairo():
    if cairo is None:
        raise SystemExit(
            'Para generar las imagenes hace falta cairocffi: pip install cairocffi'
        )

RAIZ = Path(__file__).parent.parent
SALIDA = RAIZ / 'static' / 'img' / 'og'
ANCHO, ALTO = 1200, 630


def _fuente(ctx, tam, grueso=False):
    ctx.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if grueso else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(tam)


def _partir(ctx, texto, ancho_max):
    palabras, lineas, actual = texto.split(), [], ''
    for p in palabras:
        prueba = (actual + ' ' + p).strip()
        if ctx.text_extents(prueba)[4] <= ancho_max or not actual:
            actual = prueba
        else:
            lineas.append(actual)
            actual = p
    if actual:
        lineas.append(actual)
    return lineas


def dibujar(destino, marca, titulo, dato=None, pie=None, color=(0.07, 0.07, 0.07)):
    sup = cairo.ImageSurface(cairo.FORMAT_RGB24, ANCHO, ALTO)
    ctx = cairo.Context(sup)

    # Fondo blanco con una banda de color a la izquierda: se lee en miniatura.
    ctx.set_source_rgb(1, 1, 1)
    ctx.paint()
    ctx.set_source_rgb(*color)
    ctx.rectangle(0, 0, 18, ALTO)
    ctx.fill()

    x = 80
    # Marca arriba
    _fuente(ctx, 30, grueso=True)
    ctx.set_source_rgb(*color)
    ctx.move_to(x, 100)
    ctx.show_text(marca)

    # El bloque va centrado en vertical: sin esto queda un hueco grande abajo
    # y en miniatura se lee peor.
    if dato:
        _fuente(ctx, 40)
        lineas = _partir(ctx, titulo, ANCHO - 2 * x)[:3]
        alto_bloque = 150 + 54 * len(lineas)
        y = (ALTO - alto_bloque) / 2 + 110
        _fuente(ctx, 132, grueso=True)
        ctx.set_source_rgb(*color)
        ctx.move_to(x, y)
        ctx.show_text(dato)
        y += 76
        _fuente(ctx, 40)
        ctx.set_source_rgb(0.32, 0.32, 0.32)
        for ln in lineas:
            y += 54
            ctx.move_to(x, y)
            ctx.show_text(ln)
    else:
        _fuente(ctx, 60, grueso=True)
        lineas = _partir(ctx, titulo, ANCHO - 2 * x)[:4]
        y = (ALTO - 78 * len(lineas)) / 2 + 60
        ctx.set_source_rgb(*color)
        for ln in lineas:
            ctx.move_to(x, y)
            ctx.show_text(ln)
            y += 78

    if pie:
        _fuente(ctx, 26)
        ctx.set_source_rgb(0.45, 0.45, 0.45)
        ctx.move_to(x, ALTO - 62)
        ctx.show_text(pie)

    destino.parent.mkdir(parents=True, exist_ok=True)
    sup.write_to_png(str(destino))
    # Son dibujos planos: con 8 colores se ven igual que con 64 y pesan la
    # mitad, que importa cuando son cientos.
    try:
        from PIL import Image
        im = Image.open(destino).convert('RGB')
        im.quantize(colors=8, method=Image.Quantize.MEDIANCUT).save(
            destino, optimize=True)
    except Exception:
        pass


def nombre_de(slug):
    """Un nombre corto y estable por página."""
    s = slug or 'home'
    limpio = re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:40]
    h = hashlib.md5(s.encode()).hexdigest()[:6]
    return f'{limpio}-{h}.png'


def generar(paginas, marca, color, pie, datos=None):
    """datos: slug -> texto grande que lleva esa imagen, si lo tiene."""
    _exigir_cairo()
    datos = datos or {}
    hechas = 0
    for p in paginas:
        destino = SALIDA / nombre_de(p['slug'])
        dibujar(destino, marca, p['h1'], datos.get(p['slug']), pie, color)
        hechas += 1
    return hechas


if __name__ == '__main__':
    sys.path.insert(0, str(RAIZ))
    import build

    n = generar(build.TODAS, 'hipotecas100.es', (0.73, 0.08, 0.08),
                'Hipotecas al 100 %: aval ICO, aval familiar y perfil')
    print(f'{n} imágenes en {SALIDA}')
