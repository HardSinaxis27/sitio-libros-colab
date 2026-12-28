# Sitio de Oreo: libros y cuadernos de Colab

Sitio estático de dos servicios: venta de libros y diseño de cuadernos de Google Colab.
HTML, CSS y JavaScript planos. Sin frameworks, sin build, sin dependencias, sin fuentes externas
ni CDN. Se puede publicar tal cual en GitHub Pages.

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

## Cómo publicarlo en Netlify

El destino elegido es Netlify, sin build.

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
