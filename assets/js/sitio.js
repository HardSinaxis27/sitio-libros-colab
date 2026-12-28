// JavaScript del sitio. Sin dependencias.
// 1) Pone el año actual en el pie.
// 2) Frena el formulario mientras no esté conectado a ningún servicio.

(function () {
  "use strict";

  var anio = document.getElementById("anio");
  if (anio) {
    anio.textContent = String(new Date().getFullYear());
  }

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
