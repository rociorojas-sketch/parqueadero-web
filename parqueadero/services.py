from decimal import Decimal
from django.utils import timezone
from .models import Espacio, Registro, Vehiculo, Tarifa


def calcular_valor_parqueo(registro):
    if not registro.fecha_entrada or not registro.fecha_salida or not registro.tarifa:
        return Decimal("0.00")

    tiempo = registro.fecha_salida - registro.fecha_entrada
    minutos = int(tiempo.total_seconds() / 60)

    if minutos <= 0:
        minutos = 1

    tarifa = registro.tarifa

    if tarifa.tipo_cobro == 'MINUTO':
        return Decimal(minutos) * tarifa.valor

    elif tarifa.tipo_cobro == 'QUINCENAL':
        return tarifa.valor

    elif tarifa.tipo_cobro == 'MENSUAL':
        return tarifa.valor

    return Decimal("0.00")


def asignar_espacio(vehiculo_id, tarifa_id):
    vehiculo = Vehiculo.objects.get(id=vehiculo_id)
    tarifa = Tarifa.objects.get(id=tarifa_id)

    espacio = Espacio.objects.filter(
        estado='DISPONIBLE',
        tipo_vehiculo__iexact=vehiculo.tipo_vehiculo.strip()
    ).first()

    if not espacio:
        return None

    espacio.estado = 'OCUPADO'
    espacio.save()

    registro = Registro.objects.create(
        vehiculo=vehiculo,
        espacio=espacio,
        tarifa=tarifa,
        estado='ACTIVO',
        valor=Decimal("0.00")
    )

    return registro


def liberar_espacio(registro_id):
    registro = Registro.objects.get(id=registro_id)

    if registro.estado == 'ACTIVO':
        registro.fecha_salida = timezone.now()
        registro.valor = calcular_valor_parqueo(registro)
        registro.estado = 'FINALIZADO'
        registro.save()

        if registro.espacio:
            registro.espacio.estado = 'DISPONIBLE'
            registro.espacio.save()

    return registro








