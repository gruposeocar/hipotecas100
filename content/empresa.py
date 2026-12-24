# -*- coding: utf-8 -*-
"""Datos de la empresa y del sitio. Lo marcado con [[TODO]] hay que rellenarlo
antes de publicar."""

TODO = 'POR RELLENAR'

SITIO = {
    'dominio': 'hipotecas100.es',
    'url': 'https://www.hipotecas100.es',
    'nombre': 'Hipotecas 100',
    'claim': 'Comprar sin tener el 20% ahorrado',
    'email': 'info@hipotecas100.es',
    'email_estudios': 'estudios@hipotecas100.es',
    # Teléfono de la web. Mientras no haya número propio se deja fuera del sitio.
    'telefono': '[[TODO]]',
}

EMPRESA = {
    'razon_social': 'GRUPO SEOCAR, S.L.',
    'cif': 'B70592050',
    'domicilio': 'Praza das Atochas nº 10, bajo, 15001 A Coruña',
    'registro': 'Registro Mercantil de A Coruña, tomo 3.692, folio 96, '
                'inscripción 2, hoja C-58.674',

    'footer_descripcion':
        'Explicamos cómo se consigue hoy una hipoteca del 100% en España: con aval '
        'ICO, con aval familiar o por perfil. Estudiamos tu caso gratis y te decimos '
        'si entras, antes de que pierdas el tiempo con los bancos.',

    # Advertencia obligatoria: el sitio informa y pone en contacto, no intermedia.
    'footer_legal':
        '<p style="margin:0 0 8px">© 2026 Hipotecas 100 · Sitio web propiedad de '
        'GRUPO SEOCAR, S.L. · NIF B70592050 · Praza das Atochas nº 10, bajo, '
        '15001 A Coruña</p>'
        '<p style="margin:0;max-width:64em">Hipotecas 100 es un sitio de información '
        'sobre financiación hipotecaria. <strong>No es una entidad de crédito, ni un '
        'prestamista, ni un intermediario de crédito inmobiliario</strong> inscrito en '
        'el registro del Banco de España. No concede hipotecas, no emite ofertas '
        'vinculantes, no tramita operaciones ante entidades financieras y no cobra '
        'nada por los estudios que publica o envía. Lo que hacemos es explicar cómo '
        'funciona la financiación hipotecaria y, si lo pides, revisar tus números y '
        'orientarte con ellos. Con esa información decides tú y negocias tú con la '
        'entidad que elijas. El contenido de esta web es divulgativo y no constituye '
        'asesoramiento financiero personalizado en el sentido del artículo 19 de la '
        'Ley 5/2019, de 15 de marzo, reguladora de los contratos de crédito '
        'inmobiliario.</p>',
}

# Intermediario al que se derivan los estudios. Hay que rellenarlo con los datos
# reales del bróker antes de publicar: la ley obliga a identificarlo.
# Cuando haya acuerdo con un bróker o intermediario registrado, sus datos
# van aquí Y hay que revisar los textos legales: cambia el tratamiento de
# datos y hay que identificarlo ante el usuario.
INTERMEDIARIO = None

# Identificador de medición de Google Analytics 4 (formato G-XXXXXXXXXX).
# Mientras esté vacío no se carga nada: ni script, ni cookies, ni peticiones.
ANALYTICS = 'G-E9V054EL6F'
