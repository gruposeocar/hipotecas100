# -*- coding: utf-8 -*-
"""Enlazado interno automático.

Cada par es (término que aparece en el texto, slug de destino). El generador
enlaza la PRIMERA aparición de cada término en el cuerpo de una página, nunca
en encabezados, nunca dentro de otro enlace y nunca hacia la propia página.

El orden importa: los términos más largos van primero para que no los capture
antes uno más corto.
"""

MAX_POR_PAGINA = 7

PARES = [
    # aval ICO
    ('aval ICO del Estado', 'aval-ico'),
    ('aval del Estado', 'aval-ico'),
    ('aval del ICO', 'aval-ico'),
    ('aval ICO', 'aval-ico'),
    ('cómo solicitarlo', 'aval-ico/como-solicitarlo'),
    ('entidades adheridas', 'aval-ico/como-solicitarlo'),
    ('entidad adherida', 'aval-ico/como-solicitarlo'),

    # aval familiar
    ('aval familiar', 'con-aval'),
    ('aval personal', 'con-aval'),
    ('avalista', 'con-aval'),
    ('avalar', 'con-aval'),
    ('aval de los padres', 'con-aval/padres'),
    ('garantía hipotecaria sobre otra vivienda', 'con-aval/otra-vivienda'),
    ('segunda vivienda como garantía', 'con-aval/otra-vivienda'),

    # el 100%
    ('100% más gastos', 'mas-gastos'),
    ('gastos de la compraventa', 'mas-gastos'),
    ('sin ahorros', 'sin-ahorros'),
    ('sin aval', 'sin-aval'),
    ('ratio de endeudamiento', 'requisitos'),
    ('requisitos', 'requisitos'),
    ('qué bancos', 'bancos'),
    ('entidades adheridas al aval ICO', 'bancos'),
    ('funcionario de carrera', 'funcionarios'),
    ('funcionarios', 'funcionarios'),
    ('hipoteca joven', 'jovenes'),
    ('Comunidad de Madrid', 'madrid'),
    ('CaixaBank', 'caixabank'),

    # herramienta
    ('simulador', 'simulador'),
    ('calcularlo', 'simulador'),
    ('estudio', 'estudio'),
]


# Páginas relacionadas de cada página, elegidas a mano. El enlazado automático de
# arriba solo engancha cuando el término aparece escrito en el texto, y eso dejaba
# la mayoría de las páginas con dos o tres enlaces en el cuerpo (auditoría SEO del
# 25/12/2026). Esto garantiza un mínimo de tres salidas desde cada página, con el
# texto del enlace describiendo lo que hay al otro lado.
RELACIONADAS = {
    'requisitos': [
        ('bancos', 'qué bancos dan hoy el 100 %'),
        ('sin-ahorros', 'qué opciones quedan si no tienes ahorros'),
        ('aval-ico', 'el aval ICO del Estado'),
    ],
    'mas-gastos': [
        ('caixabank', 'el 100 % más gastos en CaixaBank'),
        ('bancos', 'qué bancos dan el 100 %'),
        ('requisitos', 'los requisitos que piden'),
    ],
    'sin-ahorros': [
        ('sin-aval', 'conseguirla sin aval'),
        ('aval-ico', 'el aval ICO para la entrada'),
        ('requisitos', 'los requisitos que piden'),
    ],
    'sin-aval': [
        ('aval-ico', 'el aval ICO, que hace de aval'),
        ('bancos', 'qué bancos dan el 100 %'),
        ('requisitos', 'los requisitos que piden'),
    ],
    'bancos': [
        ('caixabank', 'la hipoteca al 100 % de CaixaBank'),
        ('aval-ico/caixabank', 'el aval ICO con CaixaBank'),
        ('requisitos', 'los requisitos que piden'),
    ],
    'funcionarios': [
        ('requisitos', 'los requisitos generales'),
        ('bancos', 'qué bancos dan el 100 %'),
        ('con-aval', 'la hipoteca con aval familiar'),
    ],
    'jovenes': [
        ('aval-ico', 'el aval ICO para menores de 35'),
        ('sin-ahorros', 'qué hacer si no tienes ahorros'),
        ('requisitos', 'los requisitos que piden'),
    ],
    'madrid': [
        ('bancos', 'qué bancos dan el 100 %'),
        ('aval-ico', 'el aval ICO del Estado'),
        ('requisitos', 'los requisitos que piden'),
    ],
    'caixabank': [
        ('aval-ico/caixabank', 'el aval ICO con CaixaBank'),
        ('mas-gastos', 'la hipoteca al 100 % más gastos'),
        ('bancos', 'el resto de bancos'),
    ],
    'aval-ico': [
        ('aval-ico/como-solicitarlo', 'cómo se solicita, paso a paso'),
        ('aval-ico/simulador', 'el simulador con aval ICO'),
        ('jovenes', 'la hipoteca joven al 100 %'),
    ],
    'aval-ico/como-solicitarlo': [
        ('aval-ico', 'qué es y qué cubre el aval ICO'),
        ('aval-ico/caixabank', 'tramitarlo con CaixaBank'),
        ('aval-ico/simulador', 'calcular la cuota con el aval'),
    ],
    'aval-ico/caixabank': [
        ('aval-ico/como-solicitarlo', 'cómo se solicita el aval'),
        ('caixabank', 'las hipotecas al 100 % de CaixaBank'),
        ('aval-ico', 'qué es y qué cubre el aval ICO'),
    ],
    'aval-ico/simulador': [
        ('aval-ico', 'qué es y qué cubre el aval ICO'),
        ('aval-ico/como-solicitarlo', 'cómo se solicita'),
        ('requisitos', 'los requisitos que piden'),
    ],
    'con-aval': [
        ('con-aval/padres', 'cuando avalan los padres'),
        ('con-aval/otra-vivienda', 'avalar con otra vivienda'),
        ('sin-aval', 'conseguirla sin aval'),
    ],
    'con-aval/padres': [
        ('con-aval', 'cómo funciona el aval familiar'),
        ('con-aval/otra-vivienda', 'avalar con otra vivienda'),
        ('requisitos', 'los requisitos que piden'),
    ],
    'con-aval/otra-vivienda': [
        ('con-aval', 'cómo funciona el aval familiar'),
        ('con-aval/padres', 'cuando avalan los padres'),
        ('bancos', 'qué bancos lo aceptan'),
    ],
    'simulador': [
        ('requisitos', 'los requisitos que piden'),
        ('bancos', 'qué bancos dan el 100 %'),
        ('aval-ico/simulador', 'el simulador con aval ICO'),
    ],
}
