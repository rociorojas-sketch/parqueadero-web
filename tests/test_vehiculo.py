import pytest
from parqueadero.models import Cliente, Vehiculo

pytestmark = pytest.mark.django_db


def test_crear_vehiculo():
    cliente = Cliente.objects.create(
        nombre="Carlos Perez",
        documento="987654321"
    )

    vehiculo = Vehiculo.objects.create(
        cliente=cliente,
        placa="ABC123",
        tipo_vehiculo="Automovil",
        marca="Mazda",
        color="Blanco"
    )

    assert vehiculo.placa == "ABC123"
    assert vehiculo.cliente.nombre == "Carlos Perez"