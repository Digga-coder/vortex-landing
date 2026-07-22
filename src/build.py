"""
Genera la landing de VORTEX en un unico archivo HTML autocontenido
(fuentes e imagenes incrustadas en base64), listo para subir a Cloudflare Pages.

Uso:
    py build.py                              -> genera ../index.html sin compra online
    py build.py https://tu-app.vercel.app    -> genera ../index.html con los botones
                                                de compra apuntando a esa URL

Para probar en local con la app de entradas corriendo:
    py build.py http://localhost:3000
"""

import base64
import os
import sys

RAIZ = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(RAIZ, '..', 'index.html')

RECURSOS = {
    '{{ORBITRON}}':  'fonts/orbitron.woff2',
    '{{P300}}':      'fonts/poppins300.woff2',
    '{{P400}}':      'fonts/poppins400.woff2',
    '{{P600}}':      'fonts/poppins600.woff2',
    '{{LOGO}}':      'assets/vortex-logo.png',
    '{{CARTEL26}}':  'assets/cartel26.jpg',
    '{{FLYER2025}}': 'assets/cartel25-small.jpg',
    '{{CHARLES}}':   'assets/charles.jpg',
    '{{ANGEL}}':     'assets/angel-new.jpg',
    '{{MIREYA}}':    'assets/mireya.jpg',
    '{{HODEI}}':     'assets/hodei.jpg',
    '{{ANTUAN}}':    'assets/antuan.jpg',
}


def b64(ruta_rel):
    with open(os.path.join(RAIZ, ruta_rel), 'rb') as f:
        return base64.b64encode(f.read()).decode()


def _resolver(tickets_url):
    """Devuelve el HTML con fuentes, imagenes y la URL de compra ya incrustadas."""
    with open(os.path.join(RAIZ, 'template.html'), encoding='utf-8') as f:
        html = f.read()

    for token, ruta in RECURSOS.items():
        if token not in html:
            raise SystemExit('Falta el marcador %s en template.html' % token)
        html = html.replace(token, b64(ruta))

    marcador = "var TICKETS_URL = '';"
    if marcador not in html:
        raise SystemExit('No encuentro la linea TICKETS_URL en template.html')
    return html.replace(marcador, "var TICKETS_URL = '%s';" % tickets_url)


def construir_fragmento(salida, tickets_url=''):
    """Version sin <html>/<head>/<body> para publicar como Artifact."""
    with open(salida, 'w', encoding='utf-8') as f:
        f.write(_resolver(tickets_url))
    print('Fragmento: %s (%.0f KB)' % (os.path.normpath(salida), os.path.getsize(salida) / 1024))


def construir(tickets_url=''):
    html = _resolver(tickets_url)
    corte = html.index('</style>') + len('</style>')
    documento = (
        '<!DOCTYPE html>\n<html lang="es">\n<head>\n<meta charset="UTF-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
        + html[:corte]
        + '\n</head>\n<body>\n'
        + html[corte:]
        + '\n</body>\n</html>\n'
    )

    with open(SALIDA, 'w', encoding='utf-8') as f:
        f.write(documento)

    destino = os.path.normpath(SALIDA)
    print('Generado: %s (%.0f KB)' % (destino, os.path.getsize(SALIDA) / 1024))
    print('Compra online: %s' % (tickets_url if tickets_url else 'desactivada (solo puntos de venta)'))


if __name__ == '__main__':
    # Por defecto, el botón de compra apunta a la tienda online.
    # Pásale otra URL como argumento para cambiarla.
    TIENDA_POR_DEFECTO = 'https://entradas.frecuenzy.com'
    construir(sys.argv[1] if len(sys.argv) > 1 else TIENDA_POR_DEFECTO)
