import pytest
from parqueadero.models import Espacio

pytestmark = pytest.mark.django_db


def test_crear_espacio():
    espacio = Espacio.objects.create(
        numero="A01",
        tipo_vehiculo="Automovil",
        estado="DISPONIBLE"
    )

    assert espacio.numero == "A01"
    assert espacio.estado == "DISPONIBLE"