import pytest
from parqueadero.models import Cliente

pytestmark = pytest.mark.django_db


def test_crear_cliente():
    cliente = Cliente.objects.create(
        nombre="Rocio Rojas",
        documento="123456789",
        telefono="3001234567",
        correo="rocio@test.com"
    )

    assert cliente.nombre == "Rocio Rojas"
    assert cliente.documento == "123456789"
