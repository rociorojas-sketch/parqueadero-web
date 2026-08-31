import pytest
from parqueadero.models import Tarifa

pytestmark = pytest.mark.django_db


def test_crear_tarifa():
    tarifa = Tarifa.objects.create(
        tipo_vehiculo="Automovil",
        tipo_cobro="MINUTO",
        valor=150
    )

    assert tarifa.tipo_vehiculo == "Automovil"
    assert tarifa.valor == 150