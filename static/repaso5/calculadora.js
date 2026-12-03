const campo = document.querySelector("#precio");
const boton = document.querySelector("#calcular");
const resultado = document.querySelector("#resultado");
boton.addEventListener("click", function () {
    const precio = parseFloat(campo.value);
    const precioIVA = precio * 1.04;
    resultado.textContent = precioIVA.toFixed(2);
});