from django.urls import path

from .api_views import (
    clientes_api,
    cliente_api,
    vehiculos_api,
    vehiculo_api,
    espacios_api,
    tarifas_api,
    tarifa_api,
    registros_api,
    registrar_entrada_api,
    registrar_salida_api,
)


urlpatterns = [

    # =========================
    # CLIENTES
    # =========================

    path(
        'clientes/',
        clientes_api,
        name='api_clientes'
    ),

    path(
        'clientes/<int:id>/',
        cliente_api,
        name='api_cliente'
    ),


    # =========================
    # VEHÍCULOS
    # =========================

    path(
        'vehiculos/',
        vehiculos_api,
        name='api_vehiculos'
    ),

    path(
        'vehiculos/<int:id>/',
        vehiculo_api,
        name='api_vehiculo'
    ),


    # =========================
    # ESPACIOS
    # =========================

    path(
        'espacios/',
        espacios_api,
        name='api_espacios'
    ),


    # =========================
    # TARIFAS
    # =========================

    path(
        'tarifas/',
        tarifas_api,
        name='api_tarifas'
    ),

    path(
        'tarifas/<int:id>/',
        tarifa_api,
        name='api_tarifa'
    ),


    # =========================
    # REGISTROS
    # =========================

    path(
        'registros/',
        registros_api,
        name='api_registros'
    ),

    path(
        'registros/entrada/',
        registrar_entrada_api,
        name='api_registrar_entrada'
    ),

    path(
        'registros/salida/<int:id>/',
        registrar_salida_api,
        name='api_registrar_salida'
    ),

]


