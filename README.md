# VORTEX · Landing 2º Aniversario

Página de aterrizaje del evento **VORTEX · 2º Aniversario** (15 agosto 2026, Pajar de Sebastián, Murchante).

**En vivo (GitHub Pages):** ver la pestaña *Settings → Pages* de este repo.

## Qué hay

```
index.html        La landing completa en UN solo archivo (fuentes e imágenes
                  incrustadas). Es lo que sirve GitHub Pages. No edites esto a mano.
src/
  template.html   El código fuente real de la página (HTML + CSS + JS)
  build.py        Genera index.html incrustando fuentes e imágenes
  assets/         Logo, cartel y fotos de los DJs (optimizadas)
  fonts/          Tipografías Orbitron y Poppins (.woff2)
.nojekyll         Para que GitHub Pages sirva los archivos tal cual
```

## Editar la página

1. Toca `src/template.html` (textos, precios, estilos…).
2. Regenera el `index.html`:

```bash
cd src
py build.py
```

3. Sube los cambios:

```bash
git add -A && git commit -m "actualizar landing" && git push
```

GitHub Pages vuelve a publicar solo en un par de minutos.

## Activar la compra online

Por defecto, el botón «Comprar entradas» lleva a los puntos de venta físicos.
Para que lleve a la tienda online (la app de entradas con Stripe + QR), pásale su URL al build:

```bash
cd src
py build.py https://TU-TIENDA.vercel.app
```

Eso regenera `index.html` con la compra online activada. Sube y listo.

## Enrutar a tu dominio

En *Settings → Pages → Custom domain* pon tu dominio (p. ej. `www.vortex...`).
GitHub creará un archivo `CNAME` en el repo. En tu proveedor de DNS apunta ese
dominio a GitHub Pages (registro CNAME a `TU-USUARIO.github.io`).
