class DatabaseStub:
    """Stub que simula base de datos real para pruebas"""

    def __init__(self):
        # Diccionario de libros: id -> disponible (True/False)
        self.libros = {
            2: True,
            3: False,
            4: True
        }
        # Diccionario de usuarios existentes
        self.usuarios = {1, 2, 3}
        # Registro de préstamos: (usuario_id, libro_id)
        self.prestamos = set()

    def libro_disponible(self, libro_id):
        return self.libros.get(libro_id, None)  # None si libro no existe

    def registrar_prestamo(self, usuario_id, libro_id):
        self.prestamos.add((usuario_id, libro_id))
        self.libros[libro_id] = False
        return True

    def registrar_devolucion(self, usuario_id, libro_id):
        if (usuario_id, libro_id) in self.prestamos:
            self.prestamos.remove((usuario_id, libro_id))
            self.libros[libro_id] = True
            return True
        return False

    def listar_libros(self):
        return [{"id": libro_id, "disponible": disponible} for libro_id, disponible in self.libros.items()]

    def usuario_existe(self, usuario_id):
        return usuario_id in self.usuarios
