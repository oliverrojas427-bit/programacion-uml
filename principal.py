from modelo_usuario import Usuario
from modelo_libro import Libro
from modelo_articulo_online import ArticuloOnline
from modelo_servidor import Servidor

usuario1 = Usuario("Ana", "López", "12345", "Calle 10", "ana10", "1234")
libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", "Sudamericana", 30.0, 1967, "Novela", 417)
articulo_online = ArticuloOnline("Python Avanzado", "John Doe", "TechWorld", 15.0, 2024, "https://techworld.com/python", "PDF")

servidor = Servidor()

print(usuario1.comprar(libro1))
print(servidor.procesa_compra(usuario1, libro1))

print("\n--- Ahora un artículo online ---")
print(usuario1.comprar(articulo_online))
print(servidor.procesa_compra(usuario1, articulo_online))