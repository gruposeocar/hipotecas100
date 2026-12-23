# -*- coding: utf-8 -*-
"""Simulador, contacto y textos legales."""

SIMULADOR = {
    'slug': 'simulador',
    'menu': 'Simulador',
    'title': 'Simulador de hipoteca al 100% y aval ICO',
    'description': 'Calcula cuánto te financia el banco, cuánto cubre el aval ICO y '
                   'cuánto tienes que poner tú de verdad. Con la cuota mensual y el '
                   'ratio de endeudamiento.',
    'h1': 'Simulador de hipoteca al 100%',
    'lead': 'Los simuladores normales parten de que tienes el 20% ahorrado. Este parte de '
            'que no lo tienes, que es la situación real de la mayoría.',
    'simulador': True,
    'cuerpo': '''
## Qué calcula

Tres cifras que normalmente hay que buscar por separado:

1. **Cuánto necesitas ahorrado de verdad.** Sumando los gastos de la compraventa, que no
   entran en la financiación aunque te den el 100% del precio.
2. **Qué cuota te queda** con el tipo y el plazo que elijas.
3. **Si el ratio cuadra.** La regla que aplica casi toda la banca española es que la suma
   de tus cuotas mensuales no pase del 35% de tus ingresos netos. El simulador te lo dice.

Esa tercera cifra es la que decide la operación, y es la que casi nadie calcula antes de
empezar a visitar pisos.

## Cómo interpretar el ratio

- **Por debajo del 30%:** cómodo. El banco no va a poner pegas por este motivo.
- **Entre el 30% y el 35%:** ajustado pero viable. Conviene no tener otras deudas abiertas.
- **Por encima del 35%:** la mayoría de entidades lo rechaza. Las salidas son alargar el
  plazo, sumar un segundo titular, cancelar otras deudas o bajar el precio de la vivienda.

Ten en cuenta que el ratio se calcula sobre **todas** tus cuotas, no solo la hipoteca. Si
pagas 250 euros de coche, esos 250 cuentan.

## Por qué el plazo cambia tanto el resultado

Alargar el plazo baja la cuota y hace que el ratio cuadre, pero encarece la operación en
total. Sobre 200.000 euros al 3%:

| Plazo | Cuota aproximada | Intereses totales |
| --- | --- | --- |
| 20 años | 1.109 € | 66.200 € |
| 25 años | 948 € | 84.500 € |
| 30 años | 843 € | 103.600 € |
| 35 años | 770 € | 123.300 € |

De 20 a 35 años la cuota baja 339 euros al mes, pero se pagan 57.100 euros más de intereses.
En operaciones al 100% el plazo largo suele ser inevitable para que el ratio entre; conviene
saber lo que cuesta y plantearse amortizar más adelante.

## Qué tipo poner

Como referencia de diciembre de 2026:

- El tipo medio de las nuevas hipotecas en España está en el **2,96%**.
- Las mejores ofertas fijas bonificadas del mercado parten del **2,75% TIN**.
- El euríbor a 12 meses ronda el **3,32%**, de modo que una variable a euríbor más
  diferencial sale hoy por encima de una fija buena.

Una operación al 100% no suele acceder a la mejor oferta del catálogo: cuenta con algunas
décimas por encima.

## Lo que el simulador no sabe

Si te la van a conceder. El cálculo dice si los números cuadran; la decisión depende además
de tu contrato, tu antigüedad, tu historial crediticio y de que la tasación acompañe al
precio.

Si el resultado te sale ajustado y quieres saber si hay margen, mándanos tu caso y lo
miramos. No cuesta nada y te ahorra ir a ciegas.
''',
}

CONTACTO = {
    'slug': 'estudio',
    'menu': 'Pedir estudio',
    'title': 'Pide tu estudio de hipoteca al 100%, gratis',
    'description': 'Cuéntanos tu caso y te decimos si puedes acceder al 100% de '
                   'financiación, por qué vía y qué entidades encajan. Gratis y sin '
                   'compromiso.',
    'h1': 'Pide tu estudio, gratis',
    'lead': 'Miramos tus números y te decimos si entras, por qué vía y qué te va a pedir '
            'el banco. Si no vemos que salga, te lo decimos también.',
    'cuerpo': '''
## Qué te vamos a decir

- Si **entras en el aval ICO** con tus ingresos, tu patrimonio y tu provincia.
- **Cuánto necesitas ahorrado** exactamente, contando los gastos de tu comunidad autónoma.
- **Qué cuota** te sale y si tu ratio de endeudamiento cuadra.
- **Qué vía** tiene sentido en tu caso: aval ICO, aval familiar, perfil o inmueble de banco.
- **Qué tipo de entidad** encaja con tu perfil.

## Qué nos hace falta saber

Con esto nos basta para una primera respuesta: ingresos netos de los compradores, cuotas de
otros préstamos, ahorro disponible, edad, tipo de contrato, precio aproximado de la vivienda
y en qué provincia.

No hace falta que mandes documentación todavía. Si el caso tiene recorrido, ya la pediremos.

## Qué pasa después

Te mandamos el estudio y ya está. Con esos números vas tú al banco, o a los bancos, y
negocias tú. No tramitamos la operación, no te presentamos ofertas de ninguna entidad
concreta y no cobramos nada, ni a ti ni a nadie, por hacerlo.

Lo decimos porque conviene saber con quién hablas: no somos un comparador que cobra
comisión por enviarte a un banco. Si en algún momento eso cambia, lo pondremos aquí bien
claro antes de que nos mandes ningún dato.

> Nunca te vamos a pedir dinero por adelantado. Si alguien te lo pide para "gestionar" una
> hipoteca, desconfía: un intermediario registrado cobra cuando la operación se firma.
''',
}

LEGALES = [
    {
        'slug': 'aviso-legal',
        'titulo': 'Aviso legal',
        'title': 'Aviso legal · Hipotecas 100',
        'description': 'Titular del sitio, condiciones de uso y naturaleza informativa del '
                       'contenido de hipotecas100.es, que informa sobre hipotecas pero no '
                       'las concede ni intermedia.',
        'cuerpo': '''
## Titular del sitio

Este sitio web es propiedad de **GRUPO SEOCAR, S.L.**, con NIF B70592050 y domicilio en
Praza das Atochas nº 10, bajo, 15001 A Coruña, inscrita en el Registro Mercantil de A
Coruña, tomo 3.692, folio 96, inscripción 2, hoja C-58.674.

Puedes contactar en info@hipotecas100.es.

## Qué es y qué no es este sitio

Hipotecas 100 es un sitio de **información** sobre financiación hipotecaria.

**No es** una entidad de crédito, ni un prestamista, ni un intermediario de crédito
inmobiliario inscrito en el registro del Banco de España. No concede préstamos, no emite
ofertas vinculantes y no realiza actividad de intermediación.

Cuando solicitas un estudio a través de este sitio, lo que recibes es un análisis de tus
números y una orientación sobre qué opciones tienes. No tramitamos la operación ante
ninguna entidad, no te presentamos ofertas de bancos concretos y no percibimos remuneración
de ninguna entidad financiera por ello.

## Sobre el contenido

El contenido de esta web tiene carácter divulgativo y general. **No constituye
asesoramiento financiero personalizado** en el sentido del artículo 19 de la Ley 5/2019, de
15 de marzo, reguladora de los contratos de crédito inmobiliario, ni recomendación de
contratar ningún producto concreto.

Las condiciones de los productos hipotecarios, los tipos de interés, los requisitos de los
programas públicos de aval y la normativa fiscal cambian con frecuencia. Aunque revisamos el
contenido periódicamente, pueden existir desfases entre lo publicado y la situación vigente
en el momento de la consulta. Antes de tomar una decisión, contrasta siempre la información
con la entidad financiera y con las fuentes oficiales.

Las menciones a entidades financieras se hacen con finalidad informativa. Las marcas y
nombres comerciales citados pertenecen a sus respectivos titulares, y su mención no implica
relación comercial, patrocinio ni recomendación.

## Propiedad intelectual

Los textos, el diseño y el código de este sitio son propiedad de GRUPO SEOCAR, S.L. Se
permite citar fragmentos con indicación de la fuente y enlace. No se permite la reproducción
íntegra de las páginas sin autorización.

## Responsabilidad

GRUPO SEOCAR, S.L. no se responsabiliza de las decisiones que el usuario adopte a partir de
la información publicada, ni del contenido de los sitios de terceros a los que se pueda
enlazar.

## Ley aplicable

Esta web se rige por la legislación española. Para cualquier controversia, las partes se
someten a los juzgados y tribunales del domicilio del consumidor.
''',
    },
    {
        'slug': 'privacidad',
        'titulo': 'Política de privacidad',
        'title': 'Política de privacidad · Hipotecas 100',
        'description': 'Quién trata tus datos, con qué finalidad, con qué base legal, '
                       'a quién se comunican y cómo ejercer tus derechos.',
        'cuerpo': '''
## Responsable del tratamiento

**GRUPO SEOCAR, S.L.**, NIF B70592050, Praza das Atochas nº 10, bajo, 15001 A Coruña.
Correo de contacto: info@hipotecas100.es.

## Qué datos tratamos y para qué

Tratamos los datos que nos facilitas en el formulario de estudio: nombre, teléfono, correo
electrónico y los datos económicos que nos cuentes sobre tu situación (ingresos, ahorro,
deudas, edad, provincia y precio de la vivienda).

**Finalidad:** estudiar tu caso y responderte con el análisis. Nada más.

**Base legal:** tu consentimiento, que prestas al marcar la casilla del formulario, y la
aplicación de medidas precontractuales a petición tuya.

## A quién comunicamos tus datos

**A nadie.** No cedemos tus datos a ninguna empresa, no los vendemos y no los usamos para
enviarte publicidad de terceros.

Si en el futuro llegamos a un acuerdo con un intermediario de crédito inmobiliario
registrado y quisiéramos trasladarle solicitudes, actualizaríamos esta política, te lo
diríamos de forma expresa antes de recoger tus datos y te pediríamos consentimiento
específico para esa cesión. Mientras no leas eso aquí, tus datos no salen de nosotros.

Nuestros proveedores tecnológicos (alojamiento y correo electrónico) pueden acceder a los
datos como encargados del tratamiento, con contrato que les obliga a confidencialidad y a
tratarlos únicamente conforme a nuestras instrucciones.

## Cuánto tiempo los conservamos

Conservamos tus datos mientras dure la gestión de tu solicitud y, después, durante los
plazos legalmente exigibles para atender posibles responsabilidades. Si nos pides la
supresión, la atendemos salvo que exista obligación legal de conservación.

## Tus derechos

Puedes ejercer en cualquier momento tus derechos de acceso, rectificación, supresión,
oposición, limitación del tratamiento y portabilidad, escribiendo a info@hipotecas100.es e
indicando el derecho que ejerces.

También puedes retirar tu consentimiento en cualquier momento, sin que ello afecte a la
licitud del tratamiento anterior, y presentar una reclamación ante la **Agencia Española de
Protección de Datos** (www.aepd.es) si consideras que no hemos atendido tu solicitud
correctamente.

## Decisiones automatizadas

No tomamos decisiones automatizadas ni elaboramos perfiles con tus datos. El estudio que te
enviamos lo revisa una persona.

## Menores

Este sitio no está dirigido a menores de edad y no recogemos conscientemente datos de
menores.
''',
    },
    {
        'slug': 'cookies',
        'titulo': 'Política de cookies',
        'title': 'Política de cookies · Hipotecas 100',
        'description': 'Qué cookies utiliza hipotecas100.es, por qué no usamos cookies de '
                       'seguimiento ni de publicidad y cómo gestionarlas desde tu '
                       'navegador.',
        'cuerpo': '''
## Qué cookies usamos

Este sitio es estático y está diseñado para funcionar **sin cookies de seguimiento ni de
publicidad**. No utilizamos cookies de terceros con fines publicitarios, ni píxeles de redes
sociales, ni herramientas que elaboren perfiles de navegación.

Las únicas cookies que pueden instalarse son **técnicas**, necesarias para que el sitio
funcione correctamente y para recordar preferencias básicas de visualización. Según el
artículo 22.2 de la Ley 34/2002 (LSSI), las cookies técnicas estrictamente necesarias están
exentas del deber de consentimiento previo.

## Si en el futuro añadimos analítica

Si en algún momento incorporamos una herramienta de analítica, actualizaremos esta página
antes de hacerlo e implantaremos el banner de consentimiento correspondiente, de forma que
puedas aceptar o rechazar esas cookies antes de que se instalen.

## Cómo gestionar las cookies desde tu navegador

Puedes configurar tu navegador para bloquear o eliminar cualquier cookie:

- **Chrome:** Configuración → Privacidad y seguridad → Cookies y otros datos de sitios.
- **Firefox:** Ajustes → Privacidad y seguridad → Cookies y datos del sitio.
- **Safari:** Preferencias → Privacidad.
- **Edge:** Configuración → Cookies y permisos del sitio.

Bloquear las cookies técnicas puede afectar al funcionamiento de algunas partes del sitio,
como el simulador.

## Más información

Si tienes dudas sobre esta política, escríbenos a info@hipotecas100.es.
''',
    },
]
