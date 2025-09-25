import pytest
from biblioteca_sistema import BibliotecaSistema
from stubs.database_stub import DatabaseStub
from stubs.auth_stub import AuthStub

# =========================
# Tests existentes
# =========================

def test_prestamo_exitoso():
    """Prueba el flujo exitoso usando stubs"""
    db_stub = DatabaseStub()
    auth_stub = AuthStub()
    sistema = BibliotecaSistema(db_stub, auth_stub)

    resultado = sistema.prestar_libro(usuario_id=1, libro_id=2)
    assert resultado == "Préstamo exitoso"

def test_usuario_no_autorizado():
    """Prueba rechazo por usuario no autorizado"""
    db_stub = DatabaseStub()
    auth_stub = AuthStub()
    sistema = BibliotecaSistema(db_stub, auth_stub)

    # Usuario 3 existe pero NO está autorizado según AuthStub
    resultado = sistema.prestar_libro(usuario_id=3, libro_id=2)
    assert resultado == "Usuario no autorizado"

def test_libro_no_disponible():
    """Prueba rechazo cuando libro no está disponible"""
    db_stub = DatabaseStub()
    auth_stub = AuthStub()
    sistema = BibliotecaSistema(db_stub, auth_stub)

    resultado = sistema.prestar_libro(usuario_id=1, libro_id=3)
    assert resultado == "Libro no disponible"

# =========================
# Nuevos tests para cobertura
# =========================

def test_devolucion_exitosa():
    """Prueba que se pueda devolver un libro prestado"""
    db_stub = DatabaseStub()
    auth_stub = AuthStub()
    sistema = BibliotecaSistema(db_stub, auth_stub)

    sistema.prestar_libro(usuario_id=1, libro_id=2)
    resultado = sistema.devolver_libro(usuario_id=1, libro_id=2)
    assert resultado == "Devolución exitosa"

def test_devolucion_libro_no_prestado():
    """Prueba que no se pueda devolver un libro que no se prestó"""
    db_stub = DatabaseStub()
    auth_stub = AuthStub()
    sistema = BibliotecaSistema(db_stub, auth_stub)

    resultado = sistema.devolver_libro(usuario_id=1, libro_id=3)
    assert resultado == "El libro no estaba prestado"

def test_usuario_inexistente():
    """Prueba intento de préstamo con usuario que no existe"""
    db_stub = DatabaseStub()
    auth_stub = AuthStub()
    sistema = BibliotecaSistema(db_stub, auth_stub)

    resultado = sistema.prestar_libro(usuario_id=99, libro_id=2)
    assert resultado == "Usuario no encontrado"

def test_libro_inexistente():
    """Prueba intento de préstamo de un libro que no existe"""
    db_stub = DatabaseStub()
    auth_stub = AuthStub()
    sistema = BibliotecaSistema(db_stub, auth_stub)

    resultado = sistema.prestar_libro(usuario_id=1, libro_id=99)
    assert resultado == "Libro no encontrado"

def test_mostrar_inventario():
    """Prueba mostrar inventario de libros"""
    db_stub = DatabaseStub()
    auth_stub = AuthStub()
    sistema = BibliotecaSistema(db_stub, auth_stub)

    inventario = sistema.mostrar_inventario()
    assert isinstance(inventario, list)
    assert len(inventario) > 0

def test_mostrar_inventario_vacio():
    """Prueba mostrar inventario cuando no hay libros"""
    class EmptyDatabaseStub(DatabaseStub):
        def listar_libros(self):
            return []

    db_stub = EmptyDatabaseStub()
    auth_stub = AuthStub()
    sistema = BibliotecaSistema(db_stub, auth_stub)

    inventario = sistema.mostrar_inventario()
    assert inventario == []
