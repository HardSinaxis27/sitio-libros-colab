# Sheetrainer CCS Labs

Sitio de una página para el laboratorio: libros digitales y cuadernos de Google Colab. Es un solo
`index.html` con el CSS dentro. Sin frameworks, sin build y sin dependencias de JavaScript.

Publicado en GitHub Pages: https://hardsinaxis27.github.io/sitio-libros-colab/

## Secciones

1. Portada con las tres palabras (Aprende. Experimenta. Construye.) y cuatro logos flotantes.
2. `#libros` — Fine-Tuning con Python, de Jhommis Carvajal, con la portada real.
3. `#colab` — las tres tarjetas que se apilan al bajar: Cuéntanos, Diseñamos, Ejecutas.
4. `#tecnologias` — el laboratorio: seis tarjetas en un track horizontal que avanza con el scroll.
5. Lema: "Aprender haciendo. Crear experimentando.", que se rellena al entrar.
6. `#contacto` — el pie, con el botón de WhatsApp.

## Animaciones

Todas son CSS con `animation-timeline` (scroll y view): la barra de progreso de arriba, las palabras
de la portada que se abren y se desvanecen, el giro de la portada del libro, el apilado de las
tarjetas de Colab, el track de Tecnologías y el relleno del lema.

- Todo el bloque animado está dentro de `@supports (animation-timeline:view())` y de
  `@media (prefers-reduced-motion:no-preference)`. Donde no hay soporte, o si el sistema pide menos
  movimiento, la página se ve completa y quieta: las tarjetas de Tecnologías se acomodan en grilla y
  el lema queda en blanco entero.
- Los tres iconos de las tarjetas de Colab son SVG propios, no emojis, para que se vean igual en
  cualquier sistema.

## Paleta y tipografía

`--ink #030d27`, `--navy #061b49`, `--blue #0755b9`, `--cyan #00c9f2`, `--ice #edf7ff`. Todas las
combinaciones de texto pasan AA (la más baja es 6.43).

Tipografías: Unbounded (títulos) y Manrope (texto), cargadas desde Google Fonts. Si no cargan, caen a
Arial.

## Archivos

```
index.html                          la página completa
assets/img/portada-fine-tuning.webp portada del libro (1092 px, 148 KB)
assets/img/portada-fine-tuning.jpg  respaldo para navegadores sin WebP
assets/img/tecnologias/*.png        los seis logos: python, colab, kaggle, huggingface, unsloth, ollama
assets/img/favicon.png              icono
assets/img/logo-150.png             la marca (triángulo y pesa), por si se necesita suelta
```

Los logos van servidos desde el propio repo, dentro del cuadro blanco redondeado. No hay ninguna
llamada a CDNs de iconos ni reemplazos por texto si una imagen falla.

## WhatsApp

Tres botones abren WhatsApp con el mensaje ya escrito. Número: **584241303136** (sin `+`, sin
espacios, sin guiones). El botón de la portada, "Descubrir", no abre WhatsApp: baja a `#libros`.

| Botón | Mensaje |
| --- | --- |
| Solicitar el libro | Hola, quiero informacion sobre Fine-Tuning con Python |
| Solicitar mi notebook | Hola, quiero solicitar un notebook personalizado de Google Colab |
| Hablemos por WhatsApp (pie) | Hola, Sheetrainer CCS Labs |

## Pendiente

- Sinopsis y precio del libro, si Oreo los quiere publicar.
- Portadas y capturas de los cuadernos de Colab.
- Dominio propio, si lo quieren.
