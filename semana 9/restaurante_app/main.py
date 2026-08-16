from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante


# =========================================================
# CONFIGURACIÓN DEL MENÚ
# =========================================================

# TUPLA:
# Las opciones del menú son información estable durante
# la ejecución del programa.
OPCIONES_MENU: tuple[str, ...] = (
    "Registrar producto",
    "Buscar producto",
    "Actualizar producto",
    "Eliminar producto",
    "Listar productos",
    "Registrar usuario",
    "Listar usuarios",
    "Mostrar categorías",
    "Salir"
)


# =========================================================
# FUNCIONES PARA PRODUCTOS
# =========================================================

def registrar_producto(restaurante: Restaurante) -> None:
    print("\n========== REGISTRAR PRODUCTO ==========")

    codigo = input("Código: ").strip()

    if not codigo:
        print("El código no puede estar vacío.")
        return

    if restaurante.buscar_producto(codigo) is not None:
        print("Error: ya existe un producto con ese código.")
        return

    nombre = input("Nombre: ").strip()

    if not nombre:
        print("El nombre no puede estar vacío.")
        return

    categoria = input("Categoría: ").strip()

    if not categoria:
        print("La categoría no puede estar vacía.")
        return

    try:
        precio = float(input("Precio: "))

        if precio < 0:
            print("El precio no puede ser negativo.")
            return

    except ValueError:
        print("Error: debe ingresar un precio numérico.")
        return

    producto = Producto(
        codigo,
        nombre,
        categoria,
        precio
    )

    if restaurante.registrar_producto(producto):
        print("Producto registrado correctamente.")
    else:
        print("No fue posible registrar el producto.")


def buscar_producto(restaurante: Restaurante) -> None:
    print("\n========== BUSCAR PRODUCTO ==========")

    codigo = input("Ingrese el código del producto: ").strip()

    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("Producto no encontrado.")
    else:
        print("\nProducto encontrado:")
        print(producto)


def actualizar_producto(restaurante: Restaurante) -> None:
    print("\n========== ACTUALIZAR PRODUCTO ==========")

    codigo = input("Código del producto a actualizar: ").strip()

    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("Producto no encontrado.")
        return

    print("\nInformación actual:")
    print(producto)

    nombre = input("Nuevo nombre: ").strip()

    if not nombre:
        print("El nombre no puede estar vacío.")
        return

    categoria = input("Nueva categoría: ").strip()

    if not categoria:
        print("La categoría no puede estar vacía.")
        return

    try:
        precio = float(input("Nuevo precio: "))

        if precio < 0:
            print("El precio no puede ser negativo.")
            return

    except ValueError:
        print("Error: debe ingresar un precio numérico.")
        return

    actualizado = restaurante.actualizar_producto(
        codigo,
        nombre,
        categoria,
        precio
    )

    if actualizado:
        print("Producto actualizado correctamente.")
    else:
        print("No fue posible actualizar el producto.")


def eliminar_producto(restaurante: Restaurante) -> None:
    print("\n========== ELIMINAR PRODUCTO ==========")

    codigo = input("Código del producto a eliminar: ").strip()

    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("Producto no encontrado.")
        return

    print("\nProducto encontrado:")
    print(producto)

    confirmacion = input(
        "¿Está seguro de eliminarlo? (s/n): "
    ).strip().lower()

    if confirmacion != "s":
        print("Operación cancelada.")
        return

    if restaurante.eliminar_producto(codigo):
        print("Producto eliminado correctamente.")
    else:
        print("No fue posible eliminar el producto.")


def listar_productos(restaurante: Restaurante) -> None:
    print("\n========== LISTA DE PRODUCTOS ==========")

    productos = restaurante.listar_productos()

    if not productos:
        print("No existen productos registrados.")
        return

    for numero, producto in enumerate(productos, start=1):
        print(f"{numero}. {producto}")


# =========================================================
# FUNCIONES PARA USUARIOS
# =========================================================

def registrar_usuario(restaurante: Restaurante) -> None:
    print("\n========== REGISTRAR USUARIO ==========")

    identificacion = input(
        "Identificación: "
    ).strip()

    if not identificacion:
        print("La identificación no puede estar vacía.")
        return

    if restaurante.buscar_usuario(identificacion) is not None:
        print(
            "Error: ya existe un usuario con esa identificación."
        )
        return

    nombre = input("Nombre: ").strip()

    if not nombre:
        print("El nombre no puede estar vacío.")
        return

    correo = input("Correo: ").strip()

    if not correo or "@" not in correo:
        print("Error: ingrese un correo válido.")
        return

    usuario = Usuario(
        identificacion,
        nombre,
        correo
    )

    if restaurante.registrar_usuario(usuario):
        print("Usuario registrado correctamente.")
    else:
        print("No fue posible registrar el usuario.")


def listar_usuarios(restaurante: Restaurante) -> None:
    print("\n========== LISTA DE USUARIOS ==========")

    usuarios = restaurante.listar_usuarios()

    if not usuarios:
        print("No existen usuarios registrados.")
        return

    for numero, usuario in enumerate(usuarios, start=1):
        print(f"{numero}. {usuario}")


# =========================================================
# FUNCIÓN PARA MOSTRAR CATEGORÍAS
# =========================================================

def mostrar_categorias(restaurante: Restaurante) -> None:
    print("\n========== CATEGORÍAS ==========")

    categorias = restaurante.obtener_categorias()

    if not categorias:
        print("No existen categorías registradas.")
        return

    for numero, categoria in enumerate(
        sorted(categorias),
        start=1
    ):
        print(f"{numero}. {categoria}")


# =========================================================
# MENÚ PRINCIPAL
# =========================================================

def mostrar_menu() -> None:
    print("\n")
    print("=" * 40)
    print("        SISTEMA DE RESTAURANTE")
    print("=" * 40)

    for numero, opcion in enumerate(OPCIONES_MENU, start=1):
        print(f"{numero}. {opcion}")

    print("=" * 40)


def ejecutar_programa() -> None:
    restaurante = Restaurante()

    # DICCIONARIO:
    # Relaciona cada opción del menú con la función
    # que debe ejecutarse.
    acciones = {
        "1": registrar_producto,
        "2": buscar_producto,
        "3": actualizar_producto,
        "4": eliminar_producto,
        "5": listar_productos,
        "6": registrar_usuario,
        "7": listar_usuarios,
        "8": mostrar_categorias
    }

    while True:
        mostrar_menu()

        opcion = input(
            "Seleccione una opción: "
        ).strip()

        if opcion == "9":
            print("\nGracias por utilizar el sistema.")
            break

        accion = acciones.get(opcion)

        if accion is None:
            print("\nError: opción no válida.")
            continue

        try:
            accion(restaurante)
        except Exception as error:
            print(
                f"\nSe produjo un error inesperado: {error}"
            )

        input("\nPresione ENTER para continuar...")


if __name__ == "__main__":
    ejecutar_programa()