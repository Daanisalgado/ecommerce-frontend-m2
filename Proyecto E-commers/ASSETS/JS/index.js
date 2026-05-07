let carrito = [];

function agregarAlCarrito(producto) {
    carrito.push(producto);

    // actualizar contador
    document.getElementById("contador").textContent = carrito.length;

    // actualizar lista
    mostrarCarrito();
}