import requests

base_url = "https://api.escuelajs.co/api/v1/"

def verificar_conexion():
    try:
        response = requests.get(f"{base_url}products", timeout=5)
        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        print("\n❌ Error al conectar con la API:")
        print(e)
        return False

def mostrar_menu():
    print("\n¡Bienvenido al sistema de gestión de productos!")
    print("==============================================")
    print("     API PLATZI FAKE STORE - CRUD ")
    print("==============================================")
    print("1. GET - Consultar todos los productos")
    print("2. GET - Consultar Producto específico")
    print("3. POST - Crear nuevo producto")
    print("4. PUT - Actualizar producto existente")
    print("5. DELETE - Eliminar producto")
    print("6. Salir")
    print("=============================================")

def consultar_todos():
    print("\n1. Consulta todos los productos")
    try:
        response = requests.get(f"{base_url}products")
        datos = response.json()
        print("\n" + "="*60)
        print(f"Código de Estado: {response.status_code}")
        print(f"LISTADO DE PRODUCTOS - Total: {len(datos)}")
        print("="*60)
        for i, producto in enumerate(datos[:10]):
            print(f"{i+1:2d}. ID: {producto['id']:3d} | {producto['title'][:30]:30s} | ${producto['price']:6.2f}")
        if len(datos) > 10:
            print(f"\n... y {len(datos)-10} productos más")
        print("="*60)
    except Exception as e:
        print("❌ Error al consultar productos:", e)

def consultar_especifico():
    print("\n2. Consultar producto específico")
    id_producto = input("Ingresa el ID del producto: ")
    try:
        response = requests.get(f"{base_url}products/{id_producto}")
        print("\n" + "="*50)
        print(f"Código de Estado: {response.status_code}")
        if response.status_code == 200:
            producto = response.json()
            print("PRODUCTO ENCONTRADO")
            print("="*50)
            print(f"ID: {producto['id']}")
            print(f"Título: {producto['title']}")
            print(f"Precio: ${producto['price']}")
            print(f"Descripción: {producto['description']}")
            print(f"Categoría: {producto['category']['name']}")
        else:
            print("❌ PRODUCTO NO ENCONTRADO")
        print("="*50)
    except Exception as e:
        print("❌ Error al consultar el producto:", e)

def crear_producto():
    print("\n3. Crear nuevo producto")
    try:
        titulo = input("Título del producto: ")
        precio = float(input("Precio: "))
        descripcion = input("Descripción: ")
        categoria_id = int(input("ID de categoría (1-5): "))

        new_product = {
            "title": titulo,
            "price": precio,
            "description": descripcion,
            "categoryId": categoria_id,
            "images": ["https://placeimg.com/640/480/any"]
        }

        response = requests.post(f"{base_url}products/", json=new_product)
        datos_post = response.json()
        print("\n" + "="*50)
        print("✅ PRODUCTO CREADO EXITOSAMENTE")
        print("="*50)
        print(f"Código de Estado: {response.status_code}")
        print(f"ID: {datos_post['id']}")
        print(f"Título: {datos_post['title']}")
        print(f"Precio: ${datos_post['price']}")
        print(f"Descripción: {datos_post['description']}")
        print(f"Categoría ID: {datos_post['category']['id']}")
        print(f"Fecha de creación: {datos_post['creationAt']}")
        print("="*50)
    except Exception as e:
        print("❌ Error al crear el producto:", e)

def actualizar_producto():
    print("\n4. Actualizar producto existente")
    try:
        id_producto = input("ID del producto a actualizar: ")
        titulo = input("Nuevo título: ")
        precio = float(input("Nuevo precio: "))
        descripcion = input("Nueva descripción: ")

        product_updated = {
            "title": titulo,
            "price": precio,
            "description": descripcion,
            "images": ["https://placeimg.com/640/480/any"]
        }

        response = requests.put(f"{base_url}products/{id_producto}", json=product_updated)
        datos_put = response.json()
        print("\n" + "="*50)
        print("✅ PRODUCTO ACTUALIZADO EXITOSAMENTE")
        print("="*50)
        print(f"Código de Estado: {response.status_code}")
        print(f"ID: {datos_put['id']}")
        print(f"Título: {datos_put['title']}")
        print(f"Precio: ${datos_put['price']}")
        print(f"Descripción: {datos_put['description']}")
        print("="*50)
    except Exception as e:
        print("❌ Error al actualizar producto:", e)

def eliminar_producto():
    print("\n5. Eliminar producto")
    id_producto = input("ID del producto a eliminar: ")
    try:
        response = requests.delete(f"{base_url}products/{id_producto}")
        print("\n" + "="*50)
        print(f"Código de Estado: {response.status_code}")
        if response.status_code == 200:
            print("✅ PRODUCTO ELIMINADO EXITOSAMENTE")
            print("="*50)
            print(f"Producto con ID {id_producto} ha sido eliminado")
        else:
            print("❌ ERROR AL ELIMINAR EL PRODUCTO")
        print("="*50)
    except Exception as e:
        print("❌ Error al eliminar producto:", e)

def pausar():
    input("\n>>> Presiona ENTER para volver al menú <<<")

# ============ PROGRAMA PRINCIPAL ============
if verificar_conexion():
    while True:
        mostrar_menu()
        opcion = input("\nSelecciona una opción (1-6): ")
        
        if opcion == "1":
            consultar_todos()
        elif opcion == "2":
            consultar_especifico()
        elif opcion == "3":
            crear_producto()
        elif opcion == "4":
            actualizar_producto()
        elif opcion == "5":
            eliminar_producto()
        elif opcion == "6":
            print("\n" + "="*50)
            print("👋 ¡Gracias por usar el sistema!")
            print("="*50)
            break
        else:
            print("\n❌ Opción no válida. Selecciona una opción del 1 al 6.")
        
        pausar()
else:
    print("\n❌ No se puede iniciar el sistema sin conexión a la API.")
