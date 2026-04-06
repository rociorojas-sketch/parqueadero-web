from django.urls import path
from .views import LoginUsuario, LogoutUsuario
from .views import (
    inicio, reporte,
    lista_clientes, crear_cliente, editar_cliente, eliminar_cliente,
    lista_vehiculos, crear_vehiculo, editar_vehiculo, eliminar_vehiculo,
    lista_registros, registrar_entrada, registrar_salida,
    lista_espacios,
    lista_tarifas, crear_tarifa, editar_tarifa, eliminar_tarifa,
    lista_usuarios, editar_usuario, lista_roles, editar_rol
)

urlpatterns = [
    path('', inicio, name='inicio'),
    path('login/', LoginUsuario.as_view(), name='login'),
    path('logout/', LogoutUsuario.as_view(), name='logout'),

    path('clientes/', lista_clientes, name='lista_clientes'),
    path('clientes/crear/', crear_cliente, name='crear_cliente'),
    path('clientes/editar/<int:id>/', editar_cliente, name='editar_cliente'),
    path('clientes/eliminar/<int:id>/', eliminar_cliente, name='eliminar_cliente'),

    path('vehiculos/', lista_vehiculos, name='lista_vehiculos'),
    path('vehiculos/crear/', crear_vehiculo, name='crear_vehiculo'),
    path('vehiculos/editar/<int:id>/', editar_vehiculo, name='editar_vehiculo'),
    path('vehiculos/eliminar/<int:id>/', eliminar_vehiculo, name='eliminar_vehiculo'),

    path('registros/', lista_registros, name='lista_registros'),
    path('registros/entrada/', registrar_entrada, name='registrar_entrada'),
    path('registros/salida/<int:id>/', registrar_salida, name='registrar_salida'),

    path('espacios/', lista_espacios, name='lista_espacios'),

    path('tarifas/', lista_tarifas, name='lista_tarifas'),
    path('tarifas/crear/', crear_tarifa, name='crear_tarifa'),
    path('tarifas/editar/<int:id>/', editar_tarifa, name='editar_tarifa'),
    path('tarifas/eliminar/<int:id>/', eliminar_tarifa, name='eliminar_tarifa'),

    path('reporte/', reporte, name='reporte'),

    path('configuracion/usuarios/', lista_usuarios, name='lista_usuarios'),
    path('configuracion/usuarios/editar/<int:id>/', editar_usuario, name='editar_usuario'),
    path('configuracion/roles/', lista_roles, name='lista_roles'),
    path('configuracion/roles/editar/<int:id>/', editar_rol, name='editar_rol'),
]




