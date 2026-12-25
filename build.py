#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generador estático de hipotecas100.es.

Uso:  python3 build.py
Deja el sitio listo en ./dist, que es lo único que se publica.
"""
import os, re, json, shutil, html, datetime, sys
from pathlib import Path

ROOT = Path(__file__).parent
DIST = ROOT / 'dist'
sys.path.insert(0, str(ROOT))

from content.empresa import ANALYTICS, SITIO, EMPRESA, INTERMEDIARIO, TODO
from content.paginas import HOME, PAGINAS_100
from content.aval import PAGINAS_AVAL
from content.otras import SIMULADOR, CONTACTO, LEGALES
from content.enlaces import PARES, MAX_POR_PAGINA, RELACIONADAS
from content.marcado import faq_de, howto_de
from tools.imagenes_sociales import nombre_de as og_nombre

SITE = SITIO['url']
HOY = datetime.date.today().isoformat()

TODAS = PAGINAS_100 + PAGINAS_AVAL + [SIMULADOR]

# ------------------------------------------------------------------ utilidades

def ver(ruta):
    """Devuelve ?v=<hash> del fichero, para que el navegador no sirva caché vieja."""
    import hashlib
    f = ROOT / 'static' / ruta.lstrip('/')
    if not f.exists():
        return ''
    return '?v=' + hashlib.md5(f.read_bytes()).hexdigest()[:8]

def esc(s):
    return html.escape(str(s), quote=True)

def slugify(s):
    import unicodedata
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:60]

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<!\w)_([^_]+)_(?!\w)', r'<em>\1</em>', s)
    s = s.replace('[[TODO]]', f'<span class="todo">{TODO}</span>')
    return s

def md(txt):
    """Markdown mínimo: párrafos, listas, negrita, enlaces, tablas, h2/h3, citas."""
    out, lines, i = [], txt.strip().split('\n'), 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1; continue
        if ln.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')])
                i += 1
            if len(rows) >= 2 and set(rows[1][0].replace(' ', '')) <= set('-:'):
                head, body = rows[0], rows[2:]
            else:
                head, body = rows[0], rows[1:]
            t = ['<div class="tscroll"><table class="ctable"><thead><tr>']
            t += [f'<th>{inline(c)}</th>' for c in head]
            t.append('</tr></thead><tbody>')
            for r in body:
                t.append('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>')
            t.append('</tbody></table></div>')
            out.append(''.join(t)); continue
        if ln.startswith('> '):
            buf = []
            while i < len(lines) and lines[i].startswith('> '):
                buf.append(lines[i][2:]); i += 1
            out.append(f'<div class="callout"><p>{inline(" ".join(buf))}</p></div>'); continue
        if ln.startswith('### '):
            out.append(f'<h3 id="{slugify(ln[4:])}">{inline(ln[4:])}</h3>'); i += 1; continue
        if ln.startswith('## '):
            out.append(f'<h2 id="{slugify(ln[3:])}">{inline(ln[3:])}</h2>'); i += 1; continue
        if ln.startswith(('- ', '* ')):
            items = []
            while i < len(lines) and lines[i].strip().startswith(('- ', '* ')):
                items.append(inline(lines[i].strip()[2:])); i += 1
            out.append('<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'); continue
        if re.match(r'^\d+\. ', ln):
            items = []
            while i < len(lines) and re.match(r'^\d+\. ', lines[i].strip()):
                items.append(inline(re.sub(r'^\d+\. ', '', lines[i].strip()))); i += 1
            out.append('<ol>' + ''.join(f'<li>{x}</li>' for x in items) + '</ol>'); continue
        buf = []
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(('#', '- ', '* ', '|', '> ')) \
                and not re.match(r'^\d+\. ', lines[i].strip()):
            buf.append(lines[i].strip()); i += 1
        out.append(f'<p>{inline(" ".join(buf))}</p>')
    return '\n'.join(out)

def plain(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()

def autoenlazar(cuerpo, slug_actual):
    """Enlaza la primera aparición de cada término, solo en texto corrido."""
    piezas = re.split(r'(<h[1-6][^>]*>.*?</h[1-6]>|<a\b.*?</a>|<table.*?</table>)',
                      cuerpo, flags=re.S)
    puestos, usados = 0, set()
    for i, pieza in enumerate(piezas):
        if i % 2 == 1:
            continue
        for termino, slug in PARES:
            if puestos >= MAX_POR_PAGINA:
                break
            if slug == slug_actual or slug in usados:
                continue
            patron = re.compile(r'(?<![\w/-])(' + re.escape(termino) + r')(?![\w-])')
            m = patron.search(pieza)
            if not m:
                continue
            pieza = pieza[:m.start()] + f'<a href="/{slug}/">{m.group(1)}</a>' + pieza[m.end():]
            usados.add(slug); puestos += 1
        piezas[i] = pieza
    return ''.join(piezas)

# ------------------------------------------------------------------- navegación
GRUPOS_NAV = [
    ('El 100%', [p for p in PAGINAS_100]),
    ('Avales', [p for p in PAGINAS_AVAL]),
]

LOGO = ('<img src="/img/logo.svg" alt="Hipotecas 100" width="190" height="30" '
        'decoding="async">')
LOGO_BLANCO = ('<img src="/img/logo-blanco.svg" alt="Hipotecas 100" width="190" height="30" '
               'decoding="async" loading="lazy">')


def css_en_linea():
    """Devuelve el CSS del sitio dentro de una etiqueta <style>.

    Son menos de 20 KB y asi el navegador no tiene que pedir una segunda vez
    al servidor antes de poder pintar nada: la hoja de estilos bloqueaba el
    renderizado y se llevaba casi un segundo de la primera pintura.
    """
    f = ROOT / 'static' / 'css' / 'site.css'
    return '<style>' + f.read_text(encoding='utf-8') + '</style>'

def analytics_html():
    """Carga Google Analytics una vez pintada la pagina (la visita se registra igual)."""
    if not ANALYTICS:
        return ''
    return ('<script>window.dataLayer=window.dataLayer||[];'
            'function gtag(){dataLayer.push(arguments);}'
            "gtag('js',new Date());"
            f"gtag('config','{ANALYTICS}');"
            'function cargaGA(){if(window.__ga)return;window.__ga=1;'
            'var s=document.createElement("script");s.async=1;'
            f's.src="https://www.googletagmanager.com/gtag/js?id={ANALYTICS}";'
            'document.head.appendChild(s);}'
            'addEventListener("load",function(){'
            'if("requestIdleCallback" in window){requestIdleCallback(cargaGA,{timeout:3000});}'
            'else{setTimeout(cargaGA,1200);}'
            '});</script>')

def nav_html():
    bloques = []
    for nombre, items in GRUPOS_NAV:
        gid = slugify(nombre)
        cols = ''.join(f'<a href="/{p["slug"]}/">{esc(p["menu"])}</a>' for p in items)
        bloques.append(f'''<div class="nav-item">
<button class="nav-btn" type="button" aria-expanded="false" data-mega="mega-{gid}">{esc(nombre)} <span class="chev" aria-hidden="true"></span></button>
<div class="mega" id="mega-{gid}" style="min-width:280px"><div class="mega-grid" style="grid-template-columns:1fr">{cols}</div></div>
</div>''')
    bloques.append(f'<div class="nav-item"><a class="nav-btn" href="/{SIMULADOR["slug"]}/">Simulador</a></div>')
    return '\n'.join(bloques)

def footer_html():
    def lista(items):
        return ''.join(f'<li><a href="/{p["slug"]}/">{esc(p["menu"])}</a></li>' for p in items)
    legal = ''.join(f'<li><a href="/{p["slug"]}/">{esc(p["titulo"])}</a></li>' for p in LEGALES)
    return f'''<footer class="site-footer">
<div class="wrap">
<div class="foot-grid">
  <div class="foot-about">
    <a class="brand" href="/" aria-label="Hipotecas 100 — inicio">{LOGO_BLANCO}</a>
    <p>{esc(EMPRESA['footer_descripcion'])}</p>
  </div>
  <div><h4>Financiación al 100%</h4><ul>{lista(PAGINAS_100)}</ul></div>
  <div><h4>Avales</h4><ul>{lista(PAGINAS_AVAL)}</ul></div>
  <div><h4>Herramientas</h4><ul>
    <li><a href="/{SIMULADOR['slug']}/">Simulador</a></li>
    <li><a href="/{CONTACTO['slug']}/">Pedir estudio</a></li>
  </ul></div>
</div>
<div class="foot-legal">
  <div>{EMPRESA['footer_legal']}</div>
  <ul>{legal}</ul>
</div>
</div>
</footer>'''

NAV = nav_html()
FOOTER = footer_html()
TICK = ('<svg class="tick" viewBox="0 0 20 20" aria-hidden="true" fill="none" '
        'stroke="currentColor" stroke-width="2.2"><path d="M4 10.5l4 4 8-9"/></svg>')

# -------------------------------------------------------------------- formulario
def formulario(origen='', sid='f'):
    return f'''<form class="quote" method="post" action="/enviar.php" id="estudio">
<h3>Pide tu estudio, gratis</h3>
<p class="sub">Miramos tu caso y te decimos si entras y por qué vía. Sin compromiso.</p>
<input type="text" name="empresa_web" tabindex="-1" autocomplete="off" class="sr-only" aria-hidden="true">
<input type="hidden" name="origen" value="{esc(origen or 'Home')}">
<div class="row2">
<div class="field"><label for="{sid}-nombre">Nombre</label>
<input id="{sid}-nombre" name="nombre" type="text" required autocomplete="given-name"></div>
<div class="field"><label for="{sid}-tel">Teléfono</label>
<input id="{sid}-tel" name="telefono" type="tel" required autocomplete="tel" inputmode="tel"></div>
</div>
<div class="field"><label for="{sid}-email">Email</label>
<input id="{sid}-email" name="email" type="email" required autocomplete="email"></div>
<div class="row2">
<div class="field"><label for="{sid}-ingresos">Ingresos netos al mes (los dos titulares)</label>
<input id="{sid}-ingresos" name="ingresos" type="number" min="0" step="50" inputmode="numeric" placeholder="2400"></div>
<div class="field"><label for="{sid}-ahorro">Ahorro disponible</label>
<input id="{sid}-ahorro" name="ahorro" type="number" min="0" step="500" inputmode="numeric" placeholder="15000"></div>
</div>
<div class="field"><label for="{sid}-msg">Cuéntanos tu caso <span style="font-weight:400;color:var(--ink-faint)">(edad, contrato, otras deudas, precio de la vivienda y provincia)</span></label>
<textarea id="{sid}-msg" name="mensaje" rows="3"></textarea></div>
<label class="consent"><input type="checkbox" name="consent" value="1" required>
<span>He leído y acepto la <a href="/privacidad/">política de privacidad</a> y que se traten mis datos para responderme. No se ceden a nadie.</span></label>
<button class="btn btn-block" type="submit">Pedir mi estudio</button>
<p class="form-note">Gratis y sin compromiso. Nunca pedimos dinero por adelantado.</p>
</form>'''

# -------------------------------------------------------------------- simulador
SIMULADOR_HTML = '''<div class="sim" id="sim">
<div class="sim-in">
  <h3>Calcula tu caso</h3>
  <div class="field"><label for="s-precio">Precio de la vivienda</label>
    <div class="inpg"><input id="s-precio" type="number" min="20000" step="1000" value="200000" inputmode="numeric"><span>€</span></div></div>
  <div class="field"><label for="s-tipovi">Tipo de vivienda</label>
    <select id="s-tipovi"><option value="10">Segunda mano (gastos ≈ 10%)</option><option value="12">Obra nueva (gastos ≈ 12%)</option></select></div>
  <div class="field"><label for="s-aval">Aval</label>
    <select id="s-aval"><option value="20">Aval ICO (20% del préstamo)</option><option value="25">Aval ICO con vivienda eficiente D o superior (25%)</option><option value="0">Sin aval: financiación del 80%</option></select></div>
  <div class="row2">
    <div class="field"><label for="s-tin">Interés (TIN)</label>
      <div class="inpg"><input id="s-tin" type="number" min="0.1" max="10" step="0.05" value="2.96" inputmode="decimal"><span>%</span></div></div>
    <div class="field"><label for="s-plazo">Plazo</label>
      <div class="inpg"><input id="s-plazo" type="number" min="5" max="40" step="1" value="30" inputmode="numeric"><span>años</span></div></div>
  </div>
  <div class="row2">
    <div class="field"><label for="s-ingresos">Ingresos netos al mes</label>
      <div class="inpg"><input id="s-ingresos" type="number" min="0" step="50" value="2400" inputmode="numeric"><span>€</span></div></div>
    <div class="field"><label for="s-deudas">Otras cuotas al mes</label>
      <div class="inpg"><input id="s-deudas" type="number" min="0" step="10" value="0" inputmode="numeric"><span>€</span></div></div>
  </div>
</div>
<div class="sim-out" aria-live="polite">
  <div class="sim-hero"><span class="sim-lab">Necesitas ahorrado</span><strong id="s-ahorro">—</strong></div>
  <dl class="sim-list">
    <div><dt>Te financia el banco</dt><dd id="s-presta">—</dd></div>
    <div><dt>De eso, lo avala el Estado</dt><dd id="s-avalado">—</dd></div>
    <div><dt>Entrada que pones tú</dt><dd id="s-entrada">—</dd></div>
    <div><dt>Gastos de la compra</dt><dd id="s-gastos">—</dd></div>
    <div class="sim-sep"><dt>Cuota mensual</dt><dd id="s-cuota">—</dd></div>
    <div><dt>Intereses en todo el plazo</dt><dd id="s-intereses">—</dd></div>
  </dl>
  <div class="sim-ratio" id="s-ratiobox"><span id="s-ratiotxt">—</span></div>
  <p class="sim-nota">Cálculo orientativo. Los gastos varían según la comunidad autónoma y el banco decide con sus propios criterios.</p>
  <a class="btn btn-block" href="/estudio/">Que lo miren con mis datos reales</a>
</div>
</div>'''

# -------------------------------------------------------------------- plantilla
def pagina(*, slug, title, description, cuerpo, schema=None, crumbs=None,
           noindex=False, imagen=None):
    canonical = f'{SITE}/' if slug == '' else f'{SITE}/{slug}/'
    crumbs_html = ''
    if crumbs:
        lis = ''.join(f'<li><a href="{c[1]}">{esc(c[0])}</a></li>' if c[1] else f'<li>{esc(c[0])}</li>'
                      for c in crumbs)
        crumbs_html = f'<nav class="crumbs wrap" aria-label="Migas de pan"><ol>{lis}</ol></nav>'
    og_imagen = ''
    if imagen:
        og_imagen = (f'<meta property="og:image" content="{SITE}/img/og/{imagen}">\n'
                     f'<meta property="og:image:width" content="1200">\n'
                     f'<meta property="og:image:height" content="630">\n'
                     f'<meta property="og:image:alt" content="{esc(title)}">\n'
                     f'<meta name="twitter:card" content="summary_large_image">\n'
                     f'<meta name="twitter:title" content="{esc(title)}">\n'
                     f'<meta name="twitter:description" content="{esc(description)}">\n'
                     f'<meta name="twitter:image" content="{SITE}/img/og/{imagen}">\n')
    sch = ''
    if schema:
        for s in (schema if isinstance(schema, list) else [schema]):
            sch += f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>\n'
    doc = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{canonical}">
{'<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'}
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="{esc(SITIO['nombre'])}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{canonical}">
{og_imagen}
<meta name="theme-color" content="#111111">
<link rel="preload" href="/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
{css_en_linea()}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
{sch}{analytics_html()}</head>
<body>
<a class="skip" href="#main">Saltar al contenido</a>
<header class="site-header">
<div class="hdr">
<a class="brand" href="/" aria-label="Hipotecas 100 — inicio">{LOGO}</a>
<button class="burger" type="button" aria-expanded="false" aria-controls="nav" aria-label="Abrir menú"><span></span><span></span><span></span></button>
<nav class="nav" id="nav" aria-label="Principal">
{NAV}
<a class="cta" href="/{CONTACTO['slug']}/">Pedir estudio</a>
</nav>
</div>
</header>
{crumbs_html}
<main id="main">
{cuerpo}
</main>
{FOOTER}
<script src="/js/site.js{ver('js/site.js')}" defer></script>
<script src="/js/sim.js{ver('js/sim.js')}" defer></script>
</body>
</html>'''
    destino = DIST / (slug or '') / 'index.html'
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(doc, encoding='utf-8')
    return canonical

# ---------------------------------------------------------------------- páginas
def relacionadas_html(slug, titulos):
    """Bloque de paginas relacionadas, elegidas a mano en content/enlaces.py."""
    items = RELACIONADAS.get(slug)
    if not items:
        return ''
    li = ''.join(
        f'<li><a href="/{destino}/">{esc(texto)}</a></li>'
        for destino, texto in items if destino != slug)
    return f'<h2 id="relacionado">Seguir leyendo</h2><ul class="relacionadas">{li}</ul>'

def indice(cuerpo_html):
    h2 = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', cuerpo_html, flags=re.S)
    if len(h2) < 3:
        return ''
    lis = ''.join(f'<li><a href="#{i}">{plain(t)}</a></li>' for i, t in h2)
    return f'<nav class="toc" aria-label="En esta página"><p>En esta página</p><ul>{lis}</ul></nav>'

def build_pagina(p):
    cuerpo = autoenlazar(md(p['cuerpo']), p['slug'])
    sim = SIMULADOR_HTML if p.get('simulador') else ''
    toc = indice(cuerpo)
    faq = p.get('faq')
    faq_html = ''
    if faq:
        items = ''.join(
            f'<details class="faq"><summary>{esc(q)}</summary><div>{md(a)}</div></details>'
            for q, a in faq)
        faq_html = f'<h2 id="preguntas">Preguntas frecuentes</h2>{items}'
    cuerpo_html = f'''<section class="hero hero-sub"><div class="wrap">
<h1>{esc(p['h1'])}</h1>
<p class="lead">{esc(p['lead'])}</p>
</div></section>
{f'<div class="wrap">{sim}</div>' if sim else ''}
<div class="wrap cols">
<article class="prose">
{toc}
{cuerpo}
{faq_html}
{relacionadas_html(p['slug'], None)}
</article>
<aside class="side">{formulario(p['menu'], 'a' + slugify(p['slug']))}</aside>
</div>'''
    crumbs = [('Inicio', '/')]
    if '/' in p['slug']:
        padre = p['slug'].split('/')[0]
        padre_p = next((x for x in TODAS if x['slug'] == padre), None)
        if padre_p:
            crumbs.append((padre_p['menu'], f'/{padre}/'))
    crumbs.append((p['menu'], ''))
    schema = [{
        '@context': 'https://schema.org', '@type': 'WebPage',
        'name': p['title'], 'description': p['description'],
        'url': f'{SITE}/{p["slug"]}/', 'inLanguage': 'es-ES',
        'isPartOf': {'@type': 'WebSite', 'name': SITIO['nombre'], 'url': SITE},
        'publisher': {'@type': 'Organization', 'name': EMPRESA['razon_social']},
    }, {
        '@context': 'https://schema.org', '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': c[0],
             **({'item': SITE + c[1]} if c[1] else {})}
            for i, c in enumerate(crumbs)],
    }]
    if not faq:
        auto = faq_de(cuerpo)
        if auto:
            schema.append(auto)
        h = howto_de(cuerpo, p['h1'], p['description'])
        if h:
            schema.append(h)
    if faq:
        schema.append({
            '@context': 'https://schema.org', '@type': 'FAQPage',
            'mainEntity': [{'@type': 'Question', 'name': q,
                            'acceptedAnswer': {'@type': 'Answer', 'text': plain(md(a))}}
                           for q, a in faq]})
    return pagina(slug=p['slug'], title=p['title'], description=p['description'],
                  imagen=og_nombre(p['slug']),
                  cuerpo=cuerpo_html, schema=schema, crumbs=crumbs)

def build_home():
    cuerpo = autoenlazar(md(HOME['cuerpo']), '')
    vent = ''.join(f'<li>{TICK}<span>{esc(v)}</span></li>' for v in HOME['ventajas'])
    tarjetas = ''.join(
        f'<a class="card" href="/{p["slug"]}/"><h3>{esc(p["menu"])}</h3><p>{esc(p["lead"][:120])}…</p></a>'
        for p in (PAGINAS_100[:3] + PAGINAS_AVAL[:1] + PAGINAS_100[5:7] ))
    cuerpo_html = f'''<section class="hero"><div class="wrap">
<h1>{esc(HOME['h1'])}</h1>
<p class="lead">{esc(HOME['lead'])}</p>
<ul class="ventajas">{vent}</ul>
</div></section>
<div class="wrap">{SIMULADOR_HTML}</div>
<div class="wrap cols">
<article class="prose">{indice(cuerpo)}{cuerpo}</article>
<aside class="side">{formulario('Home', 'h')}</aside>
</div>
<section class="wrap cards-sec"><h2>Por dónde seguir</h2><div class="cards">{tarjetas}</div></section>'''
    schema = [{
        '@context': 'https://schema.org', '@type': 'WebSite',
        'name': SITIO['nombre'], 'url': SITE, 'inLanguage': 'es-ES',
    }, {
        '@context': 'https://schema.org', '@type': 'Organization',
        'name': SITIO['nombre'], 'url': SITE,
        'legalName': EMPRESA['razon_social'], 'taxID': EMPRESA['cif'],
        'address': {'@type': 'PostalAddress', 'streetAddress': EMPRESA['domicilio'],
                    'addressCountry': 'ES'},
        'email': SITIO['email'],
    }]
    return pagina(slug='', title=HOME['title'], description=HOME['description'],
                  imagen=og_nombre(''),
                  cuerpo=cuerpo_html, schema=schema)

def build_contacto():
    cuerpo = md(CONTACTO['cuerpo'])
    cuerpo_html = f'''<section class="hero hero-sub"><div class="wrap">
<h1>{esc(CONTACTO['h1'])}</h1><p class="lead">{esc(CONTACTO['lead'])}</p></div></section>
<div class="wrap cols">
<article class="prose">{cuerpo}</article>
<aside class="side">{formulario('Estudio', 'c')}</aside>
</div>'''
    migas_c = [('Inicio', '/'), (CONTACTO['menu'], '')]
    return pagina(slug=CONTACTO['slug'], title=CONTACTO['title'],
                  imagen=og_nombre(CONTACTO['slug']),
                  schema=[{
                      '@context': 'https://schema.org', '@type': 'WebPage',
                      'name': CONTACTO['title'], 'description': CONTACTO['description'],
                      'url': f"{SITE}/{CONTACTO['slug']}/", 'inLanguage': 'es-ES',
                      'isPartOf': {'@type': 'WebSite', 'name': SITIO['nombre'], 'url': SITE},
                      'publisher': {'@type': 'Organization',
                                    'name': EMPRESA['razon_social']},
                  }, {
                      '@context': 'https://schema.org', '@type': 'BreadcrumbList',
                      'itemListElement': [
                          {'@type': 'ListItem', 'position': i + 1, 'name': c[0],
                           **({'item': SITE + c[1]} if c[1] else {})}
                          for i, c in enumerate(migas_c)],
                  }],
                  description=CONTACTO['description'], cuerpo=cuerpo_html,
                  crumbs=[('Inicio', '/'), (CONTACTO['menu'], '')])

def build_legal(p):
    migas = [('Inicio', '/'), (p['titulo'], '')]
    schema_basico = [{
        '@context': 'https://schema.org', '@type': 'WebPage',
        'name': p['title'], 'description': p['description'],
        'url': f"{SITE}/{p['slug']}/", 'inLanguage': 'es-ES',
        'isPartOf': {'@type': 'WebSite', 'name': SITIO['nombre'], 'url': SITE},
        'publisher': {'@type': 'Organization', 'name': EMPRESA['razon_social']},
    }, {
        '@context': 'https://schema.org', '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': c[0],
             **({'item': SITE + c[1]} if c[1] else {})}
            for i, c in enumerate(migas)],
    }]
    cuerpo_html = f'''<section class="hero hero-sub"><div class="wrap">
<h1>{esc(p['titulo'])}</h1></div></section>
<div class="wrap"><article class="prose prose-solo">{md(p['cuerpo'])}</article></div>'''
    return pagina(slug=p['slug'], title=p['title'], description=p['description'],
                  imagen=og_nombre(p['slug']), schema=schema_basico,
                  cuerpo=cuerpo_html, crumbs=migas)

def build_404():
    cuerpo = '''<section class="hero hero-sub"><div class="wrap">
<h1>Esta página no existe</h1>
<p class="lead">Puede que el enlace esté mal o que la hayamos movido.</p>
<p><a class="btn" href="/">Volver al inicio</a> <a class="btn btn-ghost" href="/simulador/">Ir al simulador</a></p>
</div></section>'''
    (DIST / '404.html').write_text(
        pagina(slug='_404tmp', title='Página no encontrada | Hipotecas 100',
               description='La página que buscas no existe.', cuerpo=cuerpo, noindex=True)
        and (DIST / '_404tmp' / 'index.html').read_text(encoding='utf-8'), encoding='utf-8')
    shutil.rmtree(DIST / '_404tmp', ignore_errors=True)

def build_sitemap(urls):
    x = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        x.append(f'<url><loc>{u}</loc><lastmod>{HOY}</lastmod></url>')
    x.append('</urlset>')
    (DIST / 'sitemap.xml').write_text('\n'.join(x), encoding='utf-8')
    (DIST / 'robots.txt').write_text(
        f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n', encoding='utf-8')

def build_favicon():
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
           '<rect width="64" height="64" rx="12" fill="#ba1515"/>'
           '<text x="32" y="44" text-anchor="middle" font-family="Helvetica,Arial,sans-serif" '
           'font-size="30" font-weight="bold" fill="#fff">100</text></svg>')
    (DIST / 'favicon.svg').write_text(svg, encoding='utf-8')

def copiar_estaticos():
    src = ROOT / 'static'
    for item in src.iterdir():
        destino = DIST / item.name
        if item.is_dir():
            shutil.copytree(item, destino, dirs_exist_ok=True)
        else:
            shutil.copy2(item, destino)

def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    urls = [build_home()]
    for p in TODAS:
        urls.append(build_pagina(p))
    urls.append(build_contacto())
    for p in LEGALES:
        urls.append(build_legal(p))
    build_404()
    build_sitemap(urls)
    build_favicon()
    copiar_estaticos()
    print(f'OK · {len(urls)} páginas generadas en {DIST}')
    pend = sum(1 for f in DIST.rglob('*.html') if TODO in f.read_text(encoding='utf-8'))
    if pend:
        print(f'AVISO: {pend} páginas contienen marcas "{TODO}" pendientes de rellenar.')

if __name__ == '__main__':
    main()
