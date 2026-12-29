# Pasada de rendimiento: estado

Baseline tomado el 28/12/2026 (ver baseline.json). Ojo: esa corrida salió con caché
caliente y TransferSize del CDP en 0, así que sirve de referencia parcial. La medición
buena hay que repetirla con caché limpia (Network.clearBrowserCache + user-data-dir nuevo)
y sumando el transferSize de performance.getEntriesByType('resource').

## Lo que ya se sabe del peso (medido en disco)
- index.html: 88 KB (29 KB gzip). No es el problema.
- assets total: 1,4 MB.
  - assets/img/colab: 845 KB (73 jpg, cargan solo al usar el cuaderno).
  - assets/img/portada-fine-tuning.webp: 149 KB; hay también un .jpg de 176 KB que
    probablemente ya no se usa: comprobar y borrar si es huérfano.
  - assets/img/tecnologias: 145 KB (6 png de logos).
- Fuentes: Google Fonts, Unbounded 500/800 + Manrope (los woff2 reales se ven en el
  waterfall). Revisar si se usan todos los pesos y si conviene subset.

## Plan
1. Medir bien: 360 y 1280, 4G lenta, CPU 4x, caché limpia. Guardar LCP, CLS, TBT, peso,
   peticiones y tiempo hasta poder tocar la portada.
2. Imágenes: colab a WebP (con jpg de respaldo solo si hace falta), portada y logos a
   WebP/AVIF con width/height declarados y srcset. Carga diferida real de las 73.
3. CSS crítico en línea y el resto diferido; JS diferido y sin trabajo en el arranque.
4. Menos partículas y capas animadas donde el efecto se mantenga; animaciones por
   transform/opacity.
5. Nada de quitar secciones, efectos ni el carrusel.
6. Volver a medir con el mismo escenario y entregar tabla antes/después.
