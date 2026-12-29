# SHEETRAINER · CCS LABS

Sitio de una sola página: libros digitales y cuadernos de Google Colab.
HTML, CSS y JS en un solo archivo (`index.html`), sin frameworks, sin build y sin dependencias.
Las tipografías (Unbounded y Manrope) vienen de Google Fonts; si no cargan, cae a Arial.

## Secciones

1. `#inicio` — portada: tres palabras, seis logos flotantes y la batalla de naves en canvas.
2. `#libros` — "Fine-Tuning con Python", de Jhommis Carvajal, con la portada real.
3. Banda inclinada con las tecnologías.
4. `#colab` — "Tu notebook a medida": un cuaderno de Google Colab que se puede tocar de verdad.
   Diez pestañas de casos de uso (órbitas, sueño, finanzas, texto, imágenes, datos, música, juegos,
   mapas y clima). Al elegir una, el cuaderno carga ese ejemplo, el botón de ejecutar corre sus
   celdas con su tiempo al lado y el resultado aparece como gráfico o como tabla. "Ver otro ejemplo"
   cambia de cuaderno dentro del mismo caso y el botón final de WhatsApp se reescribe con el tema
   elegido. Debajo, las tres tarjetas de siempre (Cuéntanos / Diseñamos / Ejecutas), ahora con el
   ícono de cada paso. Los 73 cuadernos de ejemplo viven en `assets/img/colab/`; el código, el CSS
   y el comportamiento son los del correo de Junior, adaptados al repo. Los íconos son SVG en línea,
   no emojis, porque los emojis del sistema no siempre se dibujan.
5. `#tecnologias` — la sección queda fija mientras se hace scroll y el carrusel avanza tarjeta por
   tarjeta: la activa al centro, más grande y con el borde encendido, las vecinas apagadas
   asomando por los lados y una fila de puntos abajo que marca en cuál vas. Cada tarjeta abre un
   diálogo con lo que esa herramienta aporta a RAG y a fine-tuning.
6. Segunda banda y el lema que se rellena.
7. `#contacto` — el pie, con el botón de WhatsApp.

## Barra superior

Header "HUD" fijo: hexágono animado, marca, menú con la sección activa iluminada y botón de
WhatsApp. Debajo de 1040 px el menú pasa a un botón de hamburguesa que abre y cierra con el
botón, con un enlace, con Escape o tocando fuera. Al bajar, la barra se achica.
Los anclajes quedan 90 px abajo del borde (`scroll-padding-top`) para que la barra no los tape.

## La batalla de la portada

Dos canvas dibujan la batalla; los disparos perforan los logos y desintegran el título.
"Repetir batalla" reinicia todo en el lugar, sin recargar ni mover el scroll. Al terminar, los
logos se quedan en pantalla con los agujeros, la quemadura y las grietas a la vista: el impacto
queda marcado. Al reiniciar se limpian esas marcas y empieza una batalla nueva.
Con `prefers-reduced-motion: reduce` no hay batalla, ni cortina, ni estelas, ni halo.

## Logos

Van servidos desde el propio repo (`assets/img/tecnologias/`), dentro del cuadro blanco
redondeado. No hay llamadas a CDNs de iconos ni reemplazos por texto si una imagen falla.

## WhatsApp

Cuatro botones abren WhatsApp con el mensaje ya escrito. Número: **584241303136** (sin `+`, sin
espacios, sin guiones).

| Botón | Mensaje |
| --- | --- |
| Hablemos (barra superior) | Hola, Sheetrainer CCS Labs |
| Solicitar el libro | Hola, quiero informacion sobre Fine-Tuning con Python |
| Solicitar mi notebook | Hola, quiero solicitar un notebook personalizado de Google Colab |
| Quiero un cuaderno de *tema* (dentro de `#colab`) | Hola, quiero un cuaderno de Google Colab de *tema*, con el caso de uso que esté elegido |
| Hablemos por WhatsApp (pie) | Hola, Sheetrainer CCS Labs |

## Rendimiento en el teléfono

Medido a 360 px con la CPU frenada 4 veces: portada con la batalla 53,8 fps; Tecnologías 56,9;
libros 59; Colab 58,4; pie 59,4. Para llegar ahí, solo en pantallas de hasta 700 px: menos naves,
menos partículas por explosión, un píxel por punto en los canvas y los brillos grandes animados
en pasos en vez de cuadro por cuadro. Ningún efecto se quitó.

## Pendiente

- Sinopsis y precio del libro, si Oreo los quiere publicar.
