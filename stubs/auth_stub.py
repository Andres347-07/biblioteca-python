class AuthStub:
    """Stub que simula autenticación"""

    def __init__(self):
        # Usuarios existentes: 1, 2, 3
        # Usuarios autorizados: 1, 2 (3 existe pero no autorizado)
        self.usuarios_existentes = {1, 2, 3}
        self.usuarios_autorizados = {1, 2}

    def verificar_usuario(self, usuario_id):
        """Devuelve True si el usuario está autorizado"""
        return usuario_id in self.usuarios_autorizados

    def usuario_valido(self, usuario_id):
        """Devuelve True si el usuario existe"""
        return usuario_id in self.usuarios_existentes
