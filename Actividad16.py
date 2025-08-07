class Libro:
    def __init__(self, titulo, autor, anoPubli):
        self.titulo = titulo
        self.autor = autor
        self.anoPubli = anoPubli

    def mostrar_info(self):
        print(f"-Titulo: {self.titulo} | Autor: {self.autor} | Año de publicacion: {self.anoPubli}")

lista_libros = []

def agrega_libros():
    try:
        titulo = input("Ingrese el titulo del libro: ")
        autor = input("Ingrese el autor del libro: ")
        anoPubli = int(input("Ingrese el año de publicacion: "))
        libros = Libro(titulo, autor, anoPubli)
        lista_libros.append(libros)
        print("Libro agregado correctamente")
    except ValueError:
        print("El año de publicacion debe ser un numero entero")

def mostrar_libros():
    if not lista_libros:
        print("No hay libros aun")
    else:
        cont = 1
        print("Lista libros")
        for libros in lista_libros:
            print(f"{cont}. ", end="")
            libros.mostrar_info()
            cont += 1
        print()

def eliminar_libros():
    BuscarLibro = input("Ingrese el nombre del libro que quiere eliminar: ")
    encontrado = False
    for libros in lista_libros:
        if libros.titulo.lower() == BuscarLibro.lower():
            lista_libros.remove(libros)
            print("Libro eliminado")
            encontrado = True
            break
    if not encontrado:
        print("Ese libro no se encontro")

while True:
    print("-------Menu-------")
    print("1. Agregar libros")
    print("2. Mostrar libros")
    print("3. Eliminar libros")
    print("4. Salir")

    try:
        opcion = int(input("Seleccione una opcion: "))
        match opcion:
            case 1:
                agrega_libros()
            case 2:
                mostrar_libros()
            case 3:
                eliminar_libros()
            case 4:
                print("Saliendo del programa")
                break
            case _:
                print("Opcion no validad")
    except ValueError:
        print("La opcion es con un numero entero")
