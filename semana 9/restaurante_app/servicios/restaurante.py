from modelos.producto import Producto
from modelos.usuario import Usuario


class Restaurante:
    def __init__(self) -> None:
        # LISTAS:
        # Se utilizan para almacenar colecciones dinámicas
        # de productos y usuarios.
        self.productos: list[Producto] = []
        self.usuarios: list[Usuario] = []

    # =========================================================
    # PRODUCTOS
    # =========================================================

    def registrar_producto(self, producto: Producto) -> bool:
        """
        Registra un producto si su código no está repetido.
        """
        if self.buscar_producto(producto.codigo) is not None:
            return False

        self.productos.append(producto)
        return True

    def buscar_producto(self, codigo: str) -> Producto | None:
        """
        Busca un producto utilizando su código.
        """
        for producto in self.productos:
            if producto.codigo.lower() == codigo.lower():
                return producto

        return None

    def actualizar_producto(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float
    ) -> bool:
        """
        Actualiza la información de un producto.
        """
        producto = self.buscar_producto(codigo)

        if producto is None:
            return False

        producto.nombre = nombre
        producto.categoria = categoria
        producto.precio = precio

        return True

    def eliminar_producto(self, codigo: str) -> bool:
        """
        Elimina un producto mediante su código.
        """
        producto = self.buscar_producto(codigo)

        if producto is None:
            return False

        self.productos.remove(producto)
        return True

    def listar_productos(self) -> list[Producto]:
        """
        Retorna la lista de productos registrados.
        """
        return self.productos

    # =========================================================
    # USUARIOS
    # =========================================================

    def registrar_usuario(self, usuario: Usuario) -> bool:
        """
        Registra un usuario si su identificación no está repetida.
        """
        if self.buscar_usuario(usuario.identificacion) is not None:
            return False

        self.usuarios.append(usuario)
        return True

    def buscar_usuario(self, identificacion: str) -> Usuario | None:
        """
        Busca un usuario mediante su identificación.
        """
        for usuario in self.usuarios:
            if (
                usuario.identificacion.lower()
                == identificacion.lower()
            ):
                return usuario

        return None

    def listar_usuarios(self) -> list[Usuario]:
        """
        Retorna la lista de usuarios registrados.
        """
        return self.usuarios

    # =========================================================
    # CATEGORÍAS
    # =========================================================

    def obtener_categorias(self) -> set[str]:
        """
        Obtiene las categorías de los productos sin duplicados.

        Se utiliza un SET porque una categoría puede aparecer
        en varios productos y solo necesitamos mostrarla una vez.
        """
        categorias: set[str] = set()

        for producto in self.productos:
            categorias.add(producto.categoria)

        return categorias