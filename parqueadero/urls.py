from django.urls import path
from django.contrib.auth import views as auth_views

from .views import (
    LoginUsuario,
    LogoutUsuario,
    inicio,
    reporte,

    # Clientes
    lista_clientes,
    crear_cliente,
    editar_cliente,
    eliminar_cliente,

    # Vehículos
    lista_vehiculos,
    crear_vehiculo,
    editar_vehiculo,
    eliminar_vehiculo,

    # Registros
    lista_registros,
    registrar_entrada,
    registrar_salida,

    # Espacios
    lista_espacios,

    # Tarifas
    lista_tarifas,
    crear_tarifa,
    editar_tarifa,
    eliminar_tarifa,

    # Usuarios
    lista_usuarios,
    crear_usuario,
    editar_usuario,
    cambiar_password_usuario,

    # Roles
    lista_roles,
    editar_rol,
)


urlpatterns = [

    # =========================
    # INICIO Y AUTENTICACIÓN
    # =========================

    path(
        '',
        inicio,
        name='inicio'
    ),

    path(
        'login/',
        LoginUsuario.as_view(),
        name='login'
    ),

    path(
        'logout/',
        LogoutUsuario.as_view(),
        name='logout'
    ),


    # =========================
    # RECUPERACIÓN DE CONTRASEÑA
    # =========================

    path(
        'password-reset/',
        auth_views.PasswordResetView.as_view(
            template_name='registration/password_reset_form.html',
            email_template_name='registration/password_reset_email.html',
            subject_template_name='registration/password_reset_subject.txt',
            success_url='/password-reset/done/'
        ),
        name='password_reset'
    ),

    path(
        'password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='registration/password_reset_done.html'
        ),
        name='password_reset_done'
    ),

    path(
        'reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='registration/password_reset_confirm.html',
            success_url='/reset/done/'
        ),
        name='password_reset_confirm'
    ),

    path(
        'reset/done/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='registration/password_reset_complete.html'
        ),
        name='password_reset_complete'
    ),


    # =========================
    # CLIENTES
    # =========================

    path(
        'clientes/',
        lista_clientes,
        name='lista_clientes'
    ),

    path(
        'clientes/crear/',
        crear_cliente,
        name='crear_cliente'
    ),

    path(
        'clientes/editar/<int:id>/',
        editar_cliente,
        name='editar_cliente'
    ),

    path(
        'clientes/eliminar/<int:id>/',
        eliminar_cliente,
        name='eliminar_cliente'
    ),


    # =========================
    # VEHÍCULOS
    # =========================

    path(
        'vehiculos/',
        lista_vehiculos,
        name='lista_vehiculos'
    ),

    path(
        'vehiculos/crear/',
        crear_vehiculo,
        name='crear_vehiculo'
    ),

    path(
        'vehiculos/editar/<int:id>/',
        editar_vehiculo,
        name='editar_vehiculo'
    ),

    path(
        'vehiculos/eliminar/<int:id>/',
        eliminar_vehiculo,
        name='eliminar_vehiculo'
    ),


    # =========================
    # REGISTROS
    # =========================

    path(
        'registros/',
        lista_registros,
        name='lista_registros'
    ),

    path(
        'registros/entrada/',
        registrar_entrada,
        name='registrar_entrada'
    ),

    path(
        'registros/salida/<int:id>/',
        registrar_salida,
        name='registrar_salida'
    ),


    # =========================
    # ESPACIOS
    # =========================

    path(
        'espacios/',
        lista_espacios,
        name='lista_espacios'
    ),


    # =========================
    # TARIFAS
    # =========================

    path(
        'tarifas/',
        lista_tarifas,
        name='lista_tarifas'
    ),

    path(
        'tarifas/crear/',
        crear_tarifa,
        name='crear_tarifa'
    ),

    path(
        'tarifas/editar/<int:id>/',
        editar_tarifa,
        name='editar_tarifa'
    ),

    path(
        'tarifas/eliminar/<int:id>/',
        eliminar_tarifa,
        name='eliminar_tarifa'
    ),


    # =========================
    # REPORTES
    # =========================

    path(
        'reporte/',
        reporte,
        name='reporte'
    ),


    # =========================
    # CONFIGURACIÓN - USUARIOS
    # =========================

    path(
        'configuracion/usuarios/',
        lista_usuarios,
        name='lista_usuarios'
    ),

    path(
        'configuracion/usuarios/crear/',
        crear_usuario,
        name='crear_usuario'
    ),

    path(
        'configuracion/usuarios/editar/<int:id>/',
        editar_usuario,
        name='editar_usuario'
    ),

    path(
        'configuracion/usuarios/cambiar-password/<int:id>/',
        cambiar_password_usuario,
        name='cambiar_password_usuario'
    ),


    # =========================
    # CONFIGURACIÓN - ROLES
    # =========================

    path(
        'configuracion/roles/',
        lista_roles,
        name='lista_roles'
    ),

    path(
        'configuracion/roles/editar/<int:id>/',
        editar_rol,
        name='editar_rol'
    ),
]





