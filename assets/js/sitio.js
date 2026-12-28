/* Sheetrainer · CCS Labs — JavaScript del sitio. Sin dependencias. */

/* ------------------------------------------------------------------
   Número de WhatsApp de Oreo, en formato internacional: código de país +
   número, sin +, sin espacios y sin guiones. Lo usan el formulario y el
   botón flotante.
   ------------------------------------------------------------------ */
const NUMERO_WHATSAPP = "584241303136";

(function () {
  "use strict";

  /* ---------- Menú del teléfono ---------- */
  const boton = document.getElementById("hamburguesa");
  const menu = document.getElementById("menu");

  function cerrarMenu() {
    if (!menu || !boton) return;
    menu.classList.remove("menu--abierto");
    boton.setAttribute("aria-expanded", "false");
    boton.setAttribute("aria-label", "Abrir menú");
  }

  if (boton && menu) {
    boton.addEventListener("click", function () {
      const abierto = menu.classList.toggle("menu--abierto");
      boton.setAttribute("aria-expanded", abierto ? "true" : "false");
      boton.setAttribute("aria-label", abierto ? "Cerrar menú" : "Abrir menú");
    });
    menu.addEventListener("click", function (e) {
      if (e.target.closest("a")) cerrarMenu();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") cerrarMenu();
    });
  }

  /* ---------- Sombra de la cabecera al bajar ---------- */
  const cabecera = document.getElementById("cabecera");
  function sombra() {
    if (!cabecera) return;
    cabecera.classList.toggle("cabecera--pegada", window.scrollY > 8);
  }
  window.addEventListener("scroll", sombra, { passive: true });
  sombra();

  /* ---------- Sección activa en el menú ---------- */
  const enlaces = Array.prototype.slice.call(document.querySelectorAll(".menu__lista a"));
  const secciones = enlaces
    .map(function (a) { return document.querySelector(a.getAttribute("href")); })
    .filter(Boolean);

  if ("IntersectionObserver" in window && secciones.length) {
    const espia = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (entrada) {
        if (!entrada.isIntersecting) return;
        enlaces.forEach(function (a) {
          const activo = a.getAttribute("href") === "#" + entrada.target.id;
          if (activo) a.setAttribute("aria-current", "true");
          else a.removeAttribute("aria-current");
        });
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    secciones.forEach(function (s) { espia.observe(s); });
  }

  /* ---------- Aparición suave ---------- */
  const menosMovimiento = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!menosMovimiento && "IntersectionObserver" in window) {
    document.documentElement.classList.add("anim");
    const ver = new IntersectionObserver(function (entradas, obs) {
      entradas.forEach(function (entrada) {
        if (entrada.isIntersecting) {
          entrada.target.classList.add("visible");
          obs.unobserve(entrada.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    document.querySelectorAll(".revelar").forEach(function (el) { ver.observe(el); });
  }

  /* ---------- Botones que llevan al formulario con el servicio elegido ---------- */
  const servicio = document.getElementById("servicio");
  document.querySelectorAll("[data-servicio]").forEach(function (boton) {
    boton.addEventListener("click", function () {
      if (servicio) {
        const valor = boton.getAttribute("data-servicio");
        Array.prototype.forEach.call(servicio.options, function (op) {
          if (op.value === valor || op.textContent === valor) servicio.value = op.value || op.textContent;
        });
      }
      const destino = document.getElementById("contacto");
      if (destino) destino.scrollIntoView({ behavior: menosMovimiento ? "auto" : "smooth", block: "start" });
      const nombre = document.getElementById("nombre");
      if (nombre) setTimeout(function () { nombre.focus({ preventScroll: true }); }, 420);
    });
  });

  /* ---------- Formulario: arma el texto y abre WhatsApp ---------- */
  const form = document.getElementById("formulario");
  const estado = document.getElementById("estado");

  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      const nombre = (document.getElementById("nombre").value || "").trim();
      const elegido = (document.getElementById("servicio").value || "").trim();
      const mensaje = (document.getElementById("mensaje").value || "").trim();

      if (!nombre || !elegido || !mensaje) {
        if (estado) estado.textContent = "Falta el nombre, el servicio o el mensaje.";
        if (!nombre) document.getElementById("nombre").focus();
        else if (!elegido) document.getElementById("servicio").focus();
        else document.getElementById("mensaje").focus();
        return;
      }

      const texto =
        "Hola, soy " + nombre + ".\n" +
        "Servicio: " + elegido + "\n\n" +
        mensaje;

      const url = "https://wa.me/" + NUMERO_WHATSAPP + "?text=" + encodeURIComponent(texto);
      if (estado) estado.textContent = "Abriendo WhatsApp con tu mensaje…";
      window.open(url, "_blank", "noopener");
    });
  }

  /* ---------- Botón de la banda de cierre ---------- */
  const ctaCierre = document.getElementById("cta-cierre");
  if (ctaCierre) {
    ctaCierre.setAttribute(
      "href",
      "https://wa.me/" + NUMERO_WHATSAPP + "?text=" +
        encodeURIComponent("Hola, vengo de la web de Sheetrainer. Quiero saber más.")
    );
    ctaCierre.setAttribute("target", "_blank");
    ctaCierre.setAttribute("rel", "noopener");
  }

  /* ---------- Botón flotante ---------- */
  const flotante = document.getElementById("flotante");
  if (flotante) {
    flotante.setAttribute(
      "href",
      "https://wa.me/" + NUMERO_WHATSAPP + "?text=" +
        encodeURIComponent("Hola, quiero consultar por un libro o un cuaderno de Colab.")
    );
    flotante.setAttribute("target", "_blank");
    flotante.setAttribute("rel", "noopener");
  }
})();
