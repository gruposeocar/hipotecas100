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
