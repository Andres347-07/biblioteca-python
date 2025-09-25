class BibliotecaSistema:
    def __init__(self, db, auth):
        self.db = db      # Inyección de dependencia
        self.auth = auth  # Inyección de dependencia

    def prestar_libro(self, usuario_id, libro_id):
        # Verificar si el usuario existe
        if not self.auth.usuario_valido(usuario_id):
            return "Usuario no encontrado"

        # Verificar autorización
        if not self.auth.verificar_usuario(usuario_id):
            return "Usuario no autorizado"

        # Verificar si el libro existe
        disponible = self.db.libro_disponible(libro_id)
        if disponible is None:
            return "Libro no encontrado"

        # Verificar disponibilidad
        if not disponible:
            return "Libro no disponible"

        # Registrar préstamo
        self.db.registrar_prestamo(usuario_id, libro_id)
        return "Préstamo exitoso"

    def devolver_libro(self, usuario_id, libro_id):
        # Verificar si el usuario existe
        if not self.auth.usuario_valido(usuario_id):
            return "Usuario no encontrado"

        # Verificar si el libro existe
        if self.db.libro_disponible(libro_id) is None:
            return "Libro no encontrado"

        # Intentar devolver
        if self.db.registrar_devolucion(usuario_id, libro_id):
            return "Devolución exitosa"
        else:
            return "El libro no estaba prestado"

    def mostrar_inventario(self):
        return self.db.listar_libros()
