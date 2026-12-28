# Sheetrainer · CCS Labs — sitio de dos servicios

Sitio estático de dos servicios: **Libros Digitales** (conocimiento que puedes aplicar) y
**Cuadernos Notebook de Colab** (herramientas para experimentar y crear). HTML, CSS y JavaScript
planos. Sin frameworks, sin build, sin dependencias, sin fuentes externas ni CDN. Se publica tal
cual en GitHub Pages o Netlify.

## Identidad

- Paleta medida de las placas de marca: azul profundo `#0B3085`, azul medio `#1E65C9`, cian
  `#2BC6EF`, amarillo `#F0C60F`, naranja `#DC7C22`, fondo `#F4F7FC`, texto `#0A1A3C`.
- Cuerpo claro; cabecera, portada y pie en azul profundo. El cian y el naranja quedan en acentos
  finos (bordes, subrayados, marcadores). El amarillo va en los botones principales y en el precio.
- Texto sobre amarillo siempre en azul profundo (nunca blanco). Todas las combinaciones usadas
  pasan AA: se verificaron una por una.
- Logo: recorte del triángulo de la placa de marca, con fondo transparente (`assets/img/logo-150.png`,
  `assets/img/favicon.png`). La frase del pie es "Tecnología con propósito humano".
- Nombres de los servicios, tal como los fijó Oreo: "Libros Digitales" y "Cuadernos Notebook de Colab".

## Archivos

```
index.html              Inicio: qué es el sitio y los dos servicios
libros.html             Grilla de libros con portada, sinopsis, precio y botón de compra
cuadernos.html          Servicio de cuadernos: qué es, qué incluye, ejemplos, cómo se pide y formulario
contacto.html           Canales de contacto
assets/css/estilos.css  Todo el estilo, con variables de color al inicio
assets/js/sitio.js      Año del pie y bloqueo del formulario mientras no esté conectado
assets/img/*.svg        Portadas y capturas de relleno
```

## Dónde está publicado

GitHub Pages: https://hardsinaxis27.github.io/sitio-libros-colab/ (repo `HardSinaxis27/sitio-libros-colab`,
rama `main`, raíz). La migración a Netlify queda para después, y no necesita build.

- **Arrastrar y soltar**: en app.netlify.com, "Add new site" → "Deploy manually" y se arrastra esta
  carpeta completa. `index.html` queda en la raíz del sitio.
- **Desde un repositorio**: repositorio con estos archivos en la raíz, build command vacío y publish
  directory `.`. El archivo `netlify.toml` ya lo deja configurado.

Rutas: todas son relativas (`assets/css/estilos.css`, `libros.html`), así que el sitio funciona igual
en la raíz del dominio, en una subcarpeta o abriendo `index.html` desde el disco.

## Qué falta antes de publicar

Todo lo marcado con borde punteado en el sitio (`data-placeholder`) es relleno:

- Nombre del sitio (aparece en el encabezado y en el pie de las cuatro páginas).
- Portadas de los libros y las capturas de los cuadernos.
- Títulos, autores, sinopsis y precios de los libros que no sean "Fine-Tuning con Python".
- Sinopsis y precio de "Fine-Tuning con Python" (no se inventaron).
- Formato de venta: digital, impreso o los dos.
- Alcance, tiempos y precios del servicio de cuadernos; la lista de "qué incluye" es un borrador.
- Correo, número de WhatsApp, horario y tiempo de respuesta.

## Lo que está pendiente de conectar

- **Compra de libros**: los botones están desactivados y marcados. Falta definir cómo se cobra
  (pasarela propia o un vendedor con pago embebido) y a dónde apunta cada botón.
- **Formulario de pedido**: no envía a ningún lado. El JavaScript lo frena y avisa que no se envió
  nada. Falta conectarlo a un servicio de formularios o a un correo.

## Decisiones técnicas

- Tipografía del sistema, sin descargas: carga rápido y no depende de terceros.
- Un solo CSS con variables; colores de marca en `:root`.
- Responsive revisado a 360 px y a 1280 px. Sin `vh` en el alto, para que nada dependa del tamaño de la ventana.
- Accesibilidad: salto al contenido, foco visible, `aria-current` en la navegación, etiquetas en
  todos los campos, `alt` en todas las imágenes, contraste alto y un aviso de estado con `tabindex="-1"`
  para que el lector de pantalla lo anuncie.
- Movimiento: los bloques aparecen con `IntersectionObserver` en 200 ms. Si el sistema pide menos
  movimiento (`prefers-reduced-motion`), aparecen de una y las tarjetas no se levantan.
- Los iconos de las tarjetas son SVG en línea: no hay peticiones extra ni imágenes que descargar.
- Peso total de la página: CSS 13 KB, JS 2 KB, logo 28 KB, portadas y capturas de muestra SVG de
  2 KB cada una. No hay ninguna imagen por encima de 30 KB.
- La portada lleva una ilustración SVG en línea (un cuaderno abierto con celdas de código y una curva
  de datos). No es una foto: cuando Oreo elija la imagen real, se reemplaza el bloque `.portada__imagen`.
- Las portadas y capturas de muestra están en tonos de la marca para que la grilla se lea como algo
  intencional y no como restos de otro diseño.
- En el teléfono las fichas de libro van en dos columnas a partir de 600 px de ancho hacia abajo.
