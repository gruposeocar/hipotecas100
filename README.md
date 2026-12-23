# hipotecas100.es

Web de nicho sobre **financiación hipotecaria al 100%**: aval ICO, aval familiar,
requisitos y simulador. Capta solicitudes de estudio que se derivan a un
intermediario de crédito inmobiliario registrado.

El otro dominio del proyecto, **quotas.es**, cubre todo tipo de hipotecas. La
frontera entre los dos es el "100" y la palabra aval: donde aparezcan, la página
vive aquí y quotas.es solo enlaza.

## Cómo funciona

Sitio estático generado con Python, sin dependencias externas.

```bash
python3 build.py          # genera dist/
python3 tools/comprobar.py # revisa enlaces, títulos, canónicas y pendientes
```

`dist/` es lo único que se publica. No se sube al repositorio: lo genera el
flujo de GitHub Actions en cada push a `main`.

## Estructura

```
build.py              generador: plantilla, markdown, enlazado interno, sitemap
content/
  empresa.py          datos del titular y aviso legal del pie
  paginas.py          home y las 9 páginas del grupo "100%"
  aval.py             aval ICO (4 páginas) y aval familiar (3)
  otras.py            simulador, página de estudio y textos legales
  enlaces.py          pares término → página para el enlazado automático
static/
  css/site.css        estilos, incluido el simulador
  js/site.js          menú
  js/sim.js           simulador: cuota, ahorro necesario y ratio
  enviar.php          recepción del formulario (Hostinger)
  .htaccess           https, www, barra final y 404
tools/comprobar.py    control de calidad previo a publicar
```

## Añadir o cambiar una página

Todo el contenido está en `content/`. Para una página nueva basta con añadir un
diccionario a la lista que corresponda:

```python
{
    'slug': 'mi-pagina',          # sin barras al principio ni al final
    'menu': 'Mi página',          # texto en el menú y en el pie
    'title': '...',               # 60 caracteres como mucho
    'description': '...',         # entre 110 y 175 caracteres
    'h1': '...',
    'lead': '...',
    'simulador': True,            # opcional: incrusta el simulador
    'cuerpo': '''
## Un apartado
Texto en markdown sencillo: **negrita**, listas, tablas, > citas.
''',
}
```

El generador se encarga del resto: migas de pan, índice de contenidos cuando hay
tres o más apartados, enlazado interno, schema.org y sitemap.

## Antes de publicar

Hay dos cosas marcadas como `[[TODO]]` en `content/empresa.py` que **hay que
rellenar por obligación legal**:

1. El teléfono del sitio, si se quiere publicar uno.
2. Los datos del intermediario de crédito inmobiliario al que se derivan los
   estudios: nombre, CIF, domicilio y número de registro del Banco de España.

El segundo punto no es opcional. La web declara que no intermedia y que cede los
datos a un intermediario registrado; hay que poder identificarlo.

## Despliegue

Cada push a `main` dispara el flujo de `.github/workflows/deploy.yml`, que:

1. Genera el sitio.
2. Pasa el control de calidad y para si hay errores.
3. Deja el resultado en la rama `publicado`, de donde Hostinger puede hacer pull.
4. Si existen los secretos `FTP_HOST`, `FTP_USER`, `FTP_PASSWORD` y `FTP_DIR`,
   sube el sitio por FTP al hosting.

Los secretos se configuran en Settings → Secrets and variables → Actions.
