// JavaScript del sitio. Sin dependencias.
// 1) Año actual en el pie.
// 2) Aparición suave de los bloques al entrar en pantalla (respeta prefers-reduced-motion).
// 3) Frena el formulario mientras no esté conectado a ningún servicio.

(function () {
  "use strict";

  var anio = document.getElementById("anio");
  if (anio) {
    anio.textContent = String(new Date().getFullYear());
  }

  // 2) Aparición suave
  var bloques = document.querySelectorAll(".revelar");
  var sinMovimiento =
    window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  if (sinMovimiento || !("IntersectionObserver" in window)) {
    Array.prototype.forEach.call(bloques, function (b) {
      b.classList.add("visible");
    });
  } else {
    document.documentElement.classList.add("anim");
    var observador = new IntersectionObserver(
      function (entradas) {
        entradas.forEach(function (entrada) {
          if (entrada.isIntersecting) {
            entrada.target.classList.add("visible");
            observador.unobserve(entrada.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -6% 0px" }
    );
    Array.prototype.forEach.call(bloques, function (b) {
      observador.observe(b);
    });
  }

  // 3) Formulario pendiente
  var formularios = document.querySelectorAll("form[data-pendiente]");
  Array.prototype.forEach.call(formularios, function (formulario) {
    formulario.addEventListener("submit", function (evento) {
      evento.preventDefault();
      var estado = formulario.querySelector("[data-estado]");
      if (estado) {
        estado.hidden = false;
        estado.textContent =
          "El formulario todavía no está conectado: no se envió nada. Falta definir a dónde llegan los pedidos.";
        estado.focus();
      }
    });
  });
})();
