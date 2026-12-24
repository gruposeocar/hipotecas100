# -*- coding: utf-8 -*-
"""Datos estructurados: lo que permite que Google y los buscadores con IA
extraigan de cada página lo que de verdad contiene.

Nada se escribe a mano: cada schema se construye del contenido ya publicado,
así que no puede decir una cosa distinta de la que lee el visitante.
"""
import re
import html as _html

MESES = ['', 'enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio',
         'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']


def _limpio(s):
    """Quita etiquetas y deja texto plano, que es lo que admite un schema."""
    s = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', s, flags=re.S | re.I)
    s = re.sub(r'<[^>]+>', ' ', s)
    s = _html.unescape(s)
    return re.sub(r'\s+', ' ', s).strip()



# Encabezados que son una pregunta aunque no lleven los signos: "Qué mira el
# banco" es la pregunta "¿Qué mira el banco?". Se le ponen los signos y nada
# más: el texto es el que el visitante lee, no uno inventado para el buscador.
INTERROGATIVAS = ('qué ', 'que ', 'cómo ', 'como ', 'cuándo ', 'cuando ',
                  'cuánto ', 'cuanto ', 'cuánta ', 'cuántos ', 'cuántas ',
                  'quién ', 'quien ', 'quiénes ', 'dónde ', 'donde ',
                  'por qué ', 'para qué ', 'cuál ', 'cual ', 'cuáles ')


def _como_pregunta(titulo):
    """Devuelve el encabezado como pregunta, o None si no lo es."""
    t = titulo.strip()
    if not t or len(t) > 110:
        return None
    if t.startswith('¿') and t.endswith('?'):
        return t
    bajo = t.lower()
    if not bajo.startswith(INTERROGATIVAS):
        return None
    # "Qué estaba pasando" o "Para qué sirve" valen; una lista numerada, no.
    if re.match(r'^\d', t):
        return None
    return '¿' + t.rstrip('.').rstrip('?') + '?'


def faq_de(cuerpo_html, maximo=10):
    """Saca las preguntas de una página ya montada.

    Vale un H3 que sea una pregunta, y también un H2: así entran tanto la
    página de preguntas frecuentes como las secciones sueltas de otras.
    La respuesta es el texto hasta el siguiente encabezado.
    """
    trozos = re.split(r'<(h2|h3)\b[^>]*>(.*?)</\1>', cuerpo_html)
    pares = []
    # trozos: [antes, nivel, titulo, cuerpo, nivel, titulo, cuerpo, ...]
    for i in range(1, len(trozos) - 1, 3):
        titulo = _limpio(trozos[i + 1])
        cuerpo = _limpio(trozos[i + 2]) if i + 2 < len(trozos) else ''
        pregunta = _como_pregunta(titulo)
        if not pregunta or len(cuerpo) < 60:
            continue
        pares.append((pregunta, cuerpo[:1200]))
        if len(pares) >= maximo:
            break
    if len(pares) < 2:          # con una sola pregunta no es una FAQ
        return None
    return {
        '@context': 'https://schema.org',
        '@type': 'FAQPage',
        'mainEntity': [
            {'@type': 'Question', 'name': p,
             'acceptedAnswer': {'@type': 'Answer', 'text': r}}
            for p, r in pares],
    }


def dataset_euribor(sitio, slug, titulo, descripcion, anio=None, mes=None,
                    valor=None, desde=None, hasta=None):
    """Las páginas del euríbor son series oficiales: eso se declara."""
    d = {
        '@context': 'https://schema.org',
        '@type': 'Dataset',
        'name': titulo,
        'description': descripcion,
        'url': f'{sitio}/{slug}/',
        'license': 'https://www.bde.es/wbe/es/aviso-legal/',
        'isAccessibleForFree': True,
        'inLanguage': 'es-ES',
        'keywords': ['euríbor', 'tipos de interés', 'hipotecas', 'España'],
        'creator': {
            '@type': 'Organization',
            'name': 'Banco de España',
            'url': 'https://www.bde.es/',
        },
        'includedInDataCatalog': {
            '@type': 'DataCatalog',
            'name': 'Boletín Estadístico del Banco de España, cuadro 19.1',
            'url': 'https://www.bde.es/webbde/es/estadis/infoest/bolest19.html',
        },
        'measurementTechnique': 'Media mensual del euríbor a 12 meses publicada '
                               'como tipo de referencia oficial del mercado hipotecario',
        'variableMeasured': {
            '@type': 'PropertyValue',
            'name': 'Euríbor a 12 meses',
            'unitText': 'por ciento anual',
        },
    }
    if valor is not None:
        d['variableMeasured']['value'] = valor
    if anio and mes:
        d['temporalCoverage'] = f'{anio}-{mes:02d}'
    elif anio:
        d['temporalCoverage'] = str(anio)
    elif desde and hasta:
        d['temporalCoverage'] = f'{desde}/{hasta}'
    return d


def producto_banco(sitio, slug, nombre, fija_bon, fija_sin, plazo, finan, fecha):
    """Ficha de banco: tipo y condiciones legibles por el buscador."""
    def _n(t):
        m = re.search(r'(\d+)[,.](\d+)', t or '')
        return float(f'{m.group(1)}.{m.group(2)}') if m else None

    bon, sin = _n(fija_bon), _n(fija_sin)
    p = {
        '@context': 'https://schema.org',
        '@type': 'FinancialProduct',
        'name': f'Hipoteca fija de {nombre}',
        'category': 'Préstamo hipotecario',
        'url': f'{sitio}/{slug}/',
        'provider': {'@type': 'BankOrCreditUnion', 'name': nombre},
        'areaServed': {'@type': 'Country', 'name': 'España'},
        'feesAndCommissionsSpecification': f'Condiciones a {fecha}. Plazo máximo {plazo}, '
                                           f'financiación hasta el {finan} del valor.',
    }
    if bon is not None:
        p['interestRate'] = {
            '@type': 'QuantitativeValue',
            'value': bon,
            'unitText': 'por ciento anual',
            'description': 'Tipo fijo bonificado cumpliendo las vinculaciones',
        }
        if sin is not None and sin != bon:
            p['interestRate']['minValue'] = bon
            p['interestRate']['maxValue'] = sin
            p['interestRate']['description'] = (
                'Del tipo fijo bonificado al tipo sin vinculaciones')
    return p


def howto_de(cuerpo_html, nombre, descripcion, maximo=12):
    """Una guía de trámite cuyos pasos van numerados es un HowTo."""
    m = re.search(r'<ol>(.*?)</ol>', cuerpo_html, flags=re.S)
    if not m:
        return None
    pasos = [_limpio(x) for x in re.findall(r'<li>(.*?)</li>', m.group(1), flags=re.S)]
    pasos = [p for p in pasos if len(p) > 25][:maximo]
    if len(pasos) < 3:
        return None
    return {
        '@context': 'https://schema.org',
        '@type': 'HowTo',
        'name': nombre,
        'description': descripcion,
        'step': [{'@type': 'HowToStep', 'position': i + 1,
                  'text': p[:500]} for i, p in enumerate(pasos)],
    }
