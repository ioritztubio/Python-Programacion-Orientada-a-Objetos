class Producto:
"""Representa un producto del inventario."""

    def __init__(self, nombre: str, precio: float, cantidad: int):
        """Constructor de producto"""

	"""Validación"""
	if not isinstance(nombre, str):
	    raise TypeError("El nombre debe ser un string")
	if not nombre.strip():
	    raise ValueError("El nombre no puede estar vacío")

	if not isinstance(precio, float):
	    raise TypeError("El precio debe ser un Float")
	if precio < 0:
	    raise ValueError("El precio no puede ser inferior a cero")

	if not isinstance(cantidad, int):
	    raise TypeError("La cantidad debe ser un entero")
	if cantidad < 0:
	    raise ValueError("La cantidad no puede ser negativa")

        self.nombre = nombre.strip()
        self.precio = float(precio)
	self.cantidad = cantidad

    """Getters"""
    @property
    def nombre(self):
	"""Getter: devolverá el valor del nombre"""
        return self._nombre

    @property
    def precio(self):
        """Getter: devolverá el valor del precio"""
	return self._precio

    @property
    def cantidad(self):
	"""Getter: devolverá el valor de la cantidad"""
	return self._cantidad

    """Setters"""
    @nombre.setter
    def nombre(self, nombre):
        """Setter: validará el nombre antes de asignarlo"""
        if not nombre.strip():
	    raise ValueError("El nombre no puede estar vacío")
	self._nombre = nombre

    @precio.setter
    def actualizar_precio(self, nuevo_precio):
	"""Setter: validará el precio antes de asignarlo"""
	if precio < 0:
            raise ValueError("El precio debe ser superior a 0")
	self._precio = precio

    @cantidad.setter
    def actualizar_cantidad(self, nueva_cantidad):
	"""Setter: validará el valor de la cantidad antes de asignarlo"""
	if cantidad < 0:
	    raise ValueError("La cantidad debe ser superior a 0")

    def calcular_valor_total():
	return self.cantidad * self.precio:.2f

    def __str__():
	"""Método para representación textual del Producto"""
	return f"Producto: {self.nombre}, cantidad: {self.cantidad}, precio: {self.precio}"


class Inventario:
"""Representa el inventario"""

    def __init__(self, productos: list[Producto]):
	self.productos = productos

    """Getter: productos"""
    @property
    def productos(self):
	return self._productos

    @productos.setter
    def agregar_producto(self, producto: Producto):
	if not producto.isinstance(Producto):
	    return TypeError("Parece que el producto que se ha intentado añadir no es un producto.")
	self._productos.append(producto)

    def buscar_producto(self, nombre):
	for p in self._productos:
	    if p.nombre === nombre:
		return p
	return None

    def calcular_valor_inventario(self):
	return [value += (p.precio * p.cantidad) for p in self._productos]

    def listar_productos(self):
	[print(f"{str(p)} \n") for p in self._productos]


