# Sheetrainer · CCS Labs

Sitio de una sola página con secciones y anclas. Dos servicios: **Libros Digitales**
(conocimiento que puedes aplicar) y **Cuadernos Notebook de Colab** (herramientas para experimentar
y crear).

HTML, CSS y JavaScript planos. Sin frameworks, sin build, sin dependencias, sin fuentes externas ni
CDN. Se publica tal cual en GitHub Pages o Netlify.

## Dónde está publicado

GitHub Pages: https://hardsinaxis27.github.io/sitio-libros-colab/ — repo
`HardSinaxis27/sitio-libros-colab`, rama `main`, raíz. La migración a Netlify queda para después y no
necesita build.

## Secciones (anclas)

`#inicio` · `#servicios` · `#libros` · `#colab` · `#tecnologias` · `#nosotros` · `#contacto`

La cabecera es fija. En pantallas de hasta 900 px el menú se despliega con el botón de hamburguesa.

Antes del pie hay una banda de cierre con el botón grande de WhatsApp, que abre el chat con el
mensaje ya escrito.

## Identidad

- Paleta medida de las placas de marca: azul profundo `#0B3085`, azul medio `#1E65C9`, cian
  `#2BC6EF`, amarillo `#F0C60F`, naranja `#DC7C22`, fondo `#F4F7FC`, texto `#0A1A3C`.
- Cuerpo claro; portada, sección de tecnologías, pie y cabecera en azul profundo. El cian y el
  naranja quedan en acentos finos. El amarillo va en los botones principales.
- Texto sobre amarillo siempre en azul profundo (nunca blanco). Todas las combinaciones usadas pasan
  AA.
- Logo: recorte del triángulo de la placa de marca, con fondo transparente
  (`assets/img/logo-150.png`, `assets/img/favicon.png`).
- Nombre: **SHEETRAINER** con una sola T, como el logo. La frase del pie es "Tecnología con propósito
  humano".

## Archivos

```
index.html                    la página completa
assets/css/estilos.css        hoja única
assets/js/sitio.js            menú, aparición suave, formulario a WhatsApp
assets/img/portada-fine-tuning.webp   portada del libro (1092 px, 148 KB)
assets/img/portada-fine-tuning.jpg    respaldo para navegadores sin WebP (900 px)
assets/img/red-nodos.svg      ilustración de la portada (red de nodos)
assets/img/franja-libros.svg  franja ilustrada de la tarjeta de libros
assets/img/franja-colab.svg   franja ilustrada de la tarjeta de cuadernos
assets/img/tecnologias/*.png  logos de la sección de tecnologías
assets/img/logo-150.png       logo con transparencia
assets/img/favicon.png        favicon
netlify.toml                  configuración para Netlify, sin build
.nojekyll                     para que GitHub Pages no procese el sitio con Jekyll
```

## El formulario y WhatsApp

El formulario no envía nada a ningún servidor. Toma el nombre, el servicio y el mensaje, arma el
texto y abre WhatsApp con `wa.me`. El número está en una constante al principio de
`assets/js/sitio.js`:

```js
const NUMERO_WHATSAPP = "584241303136";
```

Formato: código de país + número, sin `+`, sin espacios ni guiones. El botón flotante usa la misma
constante.

## Contenido pendiente

- Sinopsis y precio del libro: hoy la sinopsis es el subtítulo de la portada y el precio se consulta.
- Portadas de los cuadernos y capturas de ejemplo: todavía no hay.
- Dominio propio, si lo quieren.

## Decisiones técnicas

- Accesibilidad: salto al contenido, foco visible, `aria-current` en la navegación, etiquetas en todos
  los campos, `aria-expanded` en el menú, `alt` en las imágenes con contenido y texto alternativo
  vacío en las decorativas, contraste AA y un estado con `aria-live` para el formulario.
- Movimiento: los bloques aparecen con `IntersectionObserver` en 200 ms. Con
  `prefers-reduced-motion` aparecen de una, las tarjetas no se levantan y el scroll no se suaviza.
- Peso: CSS 16 KB, JS 6 KB, portada 148 KB en WebP (175 KB el respaldo JPEG), el resto SVG y PNG de
  pocos KB. Ninguna imagen pasa de 200 KB.
- La portada del libro se muestra entera, sin recortar ni deformar, sobre un fondo azul del mismo
  tono.
