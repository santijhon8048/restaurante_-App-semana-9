restaurante_app — Semana 9
Datos del estudiante

Nombre completo: Cesar Joel Santi Guatatuca

Asignatura: Programación Orientada a Objetos

Actividad: Semana 9 — Estructuras de datos en Python

Descripción del sistema

El proyecto restaurante_app es un sistema básico para la administración de productos y usuarios de un restaurante. El programa funciona mediante consola y permite registrar, buscar, actualizar, eliminar y listar productos, además de registrar y listar usuarios.

En esta semana se incorporaron las principales estructuras de datos de Python: list, tuple, dict y set. Cada estructura se utiliza para resolver una necesidad específica del sistema.

El proyecto mantiene una arquitectura modular, separando los modelos, los servicios y el archivo principal de ejecución.

Estructura del proyecto
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── usuario.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
├── main.py
└── README.md
Responsabilidad de los componentes
modelos/producto.py

Contiene la clase Producto, que representa un producto del restaurante.

Sus principales atributos son:

Código
Nombre
Categoría
Precio
modelos/usuario.py

Contiene la clase Usuario, que representa a una persona registrada en el sistema.

Sus principales atributos son:

Identificación
Nombre
Correo
servicios/restaurante.py

Contiene la clase Restaurante, encargada de administrar las colecciones de productos y usuarios.

Entre sus principales responsabilidades se encuentran:

Registrar productos.
Buscar productos.
Actualizar productos.
Eliminar productos.
Listar productos.
Registrar usuarios.
Listar usuarios.
Evitar códigos de productos duplicados.
Evitar identificaciones de usuarios duplicadas.
Obtener las categorías únicas de los productos.
main.py

Es el punto de entrada del programa.

Se encarga de:

Mostrar el menú interactivo.
Solicitar información mediante input().
Crear objetos Producto y Usuario.
Utilizar los métodos de la clase Restaurante.
Mostrar los resultados al usuario.
Controlar las opciones seleccionadas.
Manejar errores de entrada.

main.py no modifica directamente las listas internas de Restaurante.

README.md

Contiene la documentación del proyecto, su estructura, funcionamiento y explicación de las estructuras de datos utilizadas.

Estructuras de datos utilizadas
1. Lista — list

Las listas se utilizan en la clase Restaurante para almacenar las colecciones dinámicas de productos y usuarios.

self.productos: list[Producto] = []
self.usuarios: list[Usuario] = []

La lista es adecuada porque el sistema puede registrar una cantidad variable de productos y usuarios durante la ejecución.

Sobre la lista de productos se realizan operaciones de:

Registro.
Búsqueda.
Actualización.
Eliminación.
Listado.
2. Tupla — tuple

La tupla se utiliza en main.py para almacenar las opciones del menú principal.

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

Se utiliza una tupla porque las opciones principales del menú son información estable y no necesitan modificarse durante la ejecución del programa.

3. Diccionario — dict

El diccionario se utiliza en main.py para relacionar cada opción del menú con la función que debe ejecutarse.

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

Esta estructura permite establecer una relación de:

opción → función

Por ejemplo, cuando el usuario selecciona la opción 1, el programa ejecuta la función registrar_producto.

4. Conjunto — set

El conjunto se utiliza en Restaurante para obtener las categorías de los productos sin elementos repetidos.

categorias: set[str] = set()

for producto in self.productos:
    categorias.add(producto.categoria)

El set es adecuado para esta necesidad porque no permite elementos duplicados.

Por ejemplo, si existen varios productos pertenecientes a la categoría Bebidas, esta categoría solamente se mostrará una vez.

Funcionalidades del sistema

El menú principal permite realizar las siguientes operaciones:

========================================
        SISTEMA DE RESTAURANTE
========================================
1. Registrar producto
2. Buscar producto
3. Actualizar producto
4. Eliminar producto
5. Listar productos
----------------------------------------
6. Registrar usuario
7. Listar usuarios
----------------------------------------
8. Mostrar categorías
9. Salir
Productos

El sistema permite:

Registrar productos.
Buscar productos mediante su código.
Actualizar productos.
Eliminar productos.
Listar todos los productos.
Evitar códigos de productos duplicados.
Usuarios

El sistema permite:

Registrar usuarios.
Listar usuarios.
Evitar identificaciones duplicadas.
Categorías

El sistema permite mostrar las categorías registradas sin repetirlas utilizando un conjunto (set).

Validaciones

El programa incluye diferentes validaciones para evitar errores:

No permite códigos de productos duplicados.
No permite identificaciones de usuarios duplicadas.
No permite precios negativos.
Verifica que el precio ingresado sea numérico.
Verifica que los campos obligatorios no estén vacíos.
Realiza una validación básica del correo electrónico.
Controla las opciones incorrectas del menú.
Utiliza manejo de excepciones para evitar que entradas incorrectas detengan el programa.
Ejemplos de datos para probar el sistema

Los datos se ingresan mediante la consola utilizando input().

Productos

Se pueden utilizar datos como:

Código: P001
Nombre: Ceviche
Categoría: Platos especiales
Precio: 8.50

Otro ejemplo:

Código: P002
Nombre: Encebollado
Categoría: Desayunos
Precio: 3.50

Otro producto:

Código: P003
Nombre: Jugo de mora
Categoría: Bebidas
Precio: 2.00
Usuarios

Se pueden utilizar datos como:

Identificación: 001
Nombre: Juan
Correo: juan@gmail.com

Otro usuario:

Identificación: 002
Nombre: Joel
Correo: joel@gmail.com

Estos datos son únicamente ejemplos. El usuario puede ingresar diferentes nombres, correos y productos durante la ejecución.

Instrucciones para ejecutar el programa
1. Abrir la carpeta del proyecto

Abrir una terminal dentro de la carpeta:

restaurante_app
2. Ejecutar main.py

Utilizar el siguiente comando:

python main.py

En algunos sistemas también puede utilizarse:

python3 main.py
3. Utilizar el menú

El programa mostrará el menú principal y solicitará al usuario que seleccione una opción.

Por ejemplo:

Seleccione una opción: 1

Después solicitará los datos necesarios para registrar el producto.

El programa continuará funcionando hasta seleccionar:

9. Salir
Reflexión

La selección de una estructura de datos adecuada es importante porque cada estructura permite resolver diferentes necesidades de un programa de una manera más eficiente y organizada.

En este proyecto se utilizaron listas para almacenar colecciones dinámicas de productos y usuarios, ya que estos datos pueden aumentar o disminuir durante la ejecución. Se utilizó una tupla para mantener las opciones del menú, debido a que esta información permanece estable. El diccionario permitió relacionar las opciones del menú con las funciones correspondientes, facilitando la organización del programa. Finalmente, el conjunto permitió obtener las categorías de los productos sin repetir valores.

Por lo tanto, elegir correctamente una estructura de datos ayuda a organizar mejor la información, simplificar las operaciones y hacer que el código sea más claro y fácil de mantener. En este proyecto, cada estructura fue utilizada para una necesidad concreta y no solamente para demostrar su sintaxis.