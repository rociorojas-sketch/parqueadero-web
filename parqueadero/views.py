from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from django.utils import timezone

from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.models import User, Group, Permission
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from .models import Cliente, Vehiculo, Registro, Espacio, Tarifa
from .services import asignar_espacio, liberar_espacio


# =========================================================
# AUTENTICACIÓN
# =========================================================

class LoginUsuario(LoginView):
    template_name = 'registration/login.html'


class LogoutUsuario(LogoutView):
    pass


# =========================================================
# INICIO / DASHBOARD
# =========================================================

@login_required
def inicio(request):

    hoy = timezone.now().date()

    total_espacios = Espacio.objects.count()

    espacios_disponibles = Espacio.objects.filter(
        estado='DISPONIBLE'
    ).count()

    espacios_ocupados = Espacio.objects.filter(
        estado='OCUPADO'
    ).count()

    registros_activos = Registro.objects.filter(
        estado='ACTIVO'
    ).count()

    ingresos_hoy = Registro.objects.filter(
        estado='FINALIZADO',
        fecha_salida__date=hoy
    ).aggregate(
        total=Sum('valor')
    )['total'] or 0

    ultimos_registros = Registro.objects.select_related(
        'vehiculo',
        'vehiculo__cliente',
        'espacio',
        'tarifa'
    ).order_by('-fecha_entrada')[:5]

    porcentaje_ocupacion = 0

    if total_espacios > 0:
        porcentaje_ocupacion = int(
            (espacios_ocupados / total_espacios) * 100
        )

    context = {
        'total_espacios': total_espacios,
        'espacios_disponibles': espacios_disponibles,
        'espacios_ocupados': espacios_ocupados,
        'registros_activos': registros_activos,
        'ingresos_hoy': ingresos_hoy,
        'ultimos_registros': ultimos_registros,
        'porcentaje_ocupacion': porcentaje_ocupacion,
    }

    return render(
        request,
        'dashboard/dashboard.html',
        context
    )


# =========================================================
# REPORTES
# =========================================================

@login_required
@permission_required(
    'parqueadero.view_registro',
    raise_exception=True
)
def reporte(request):

    hoy = timezone.now().date()

    ingresos_hoy = Registro.objects.filter(
        estado='FINALIZADO',
        fecha_salida__date=hoy
    ).aggregate(
        total=Sum('valor')
    )['total'] or 0

    ingresos_totales = Registro.objects.filter(
        estado='FINALIZADO'
    ).aggregate(
        total=Sum('valor')
    )['total'] or 0

    total_registros = Registro.objects.count()

    activos = Registro.objects.filter(
        estado='ACTIVO'
    ).count()

    finalizados = Registro.objects.filter(
        estado='FINALIZADO'
    ).count()

    ultimos_finalizados = Registro.objects.select_related(
        'vehiculo',
        'vehiculo__cliente',
        'tarifa'
    ).filter(
        estado='FINALIZADO'
    ).order_by('-fecha_salida')[:5]

    porcentaje_ingresos = 0

    if ingresos_totales > 0:
        porcentaje_ingresos = int(
            (ingresos_hoy / ingresos_totales) * 100
        )

    porcentaje_activos = 0

    if total_registros > 0:
        porcentaje_activos = int(
            (activos / total_registros) * 100
        )

    porcentaje_finalizados = 0

    if total_registros > 0:
        porcentaje_finalizados = int(
            (finalizados / total_registros) * 100
        )

    context = {
        'ingresos_hoy': ingresos_hoy,
        'ingresos_totales': ingresos_totales,
        'total_registros': total_registros,
        'activos': activos,
        'finalizados': finalizados,
        'ultimos_finalizados': ultimos_finalizados,
        'porcentaje_ingresos': porcentaje_ingresos,
        'porcentaje_activos': porcentaje_activos,
        'porcentaje_finalizados': porcentaje_finalizados,
    }

    return render(
        request,
        'reportes/reporte.html',
        context
    )


# =========================================================
# CLIENTES
# =========================================================

@login_required
def lista_clientes(request):

    clientes = Cliente.objects.all().order_by('nombre')

    return render(
        request,
        'clientes/lista_clientes.html',
        {'clientes': clientes}
    )


@login_required
@permission_required(
    'parqueadero.add_cliente',
    raise_exception=True
)
def crear_cliente(request):

    if request.method == 'POST':

        Cliente.objects.create(
            nombre=request.POST.get('nombre'),
            documento=request.POST.get('documento'),
            telefono=request.POST.get('telefono'),
            correo=request.POST.get('correo')
        )

        return redirect('lista_clientes')

    return render(
        request,
        'clientes/crear_cliente.html'
    )


@login_required
@permission_required(
    'parqueadero.change_cliente',
    raise_exception=True
)
def editar_cliente(request, id):

    cliente = get_object_or_404(
        Cliente,
        id=id
    )

    if request.method == 'POST':

        cliente.nombre = request.POST.get('nombre')
        cliente.documento = request.POST.get('documento')
        cliente.telefono = request.POST.get('telefono')
        cliente.correo = request.POST.get('correo')

        cliente.save()

        return redirect('lista_clientes')

    return render(
        request,
        'clientes/editar_cliente.html',
        {'cliente': cliente}
    )


@login_required
@permission_required(
    'parqueadero.delete_cliente',
    raise_exception=True
)
def eliminar_cliente(request, id):

    cliente = get_object_or_404(
        Cliente,
        id=id
    )

    if request.method == 'POST':

        cliente.delete()

        return redirect('lista_clientes')

    return render(
        request,
        'clientes/eliminar_cliente.html',
        {'cliente': cliente}
    )


# =========================================================
# VEHÍCULOS
# =========================================================

@login_required
def lista_vehiculos(request):

    vehiculos = Vehiculo.objects.select_related(
        'cliente'
    ).order_by('placa')

    return render(
        request,
        'vehiculos/lista_vehiculos.html',
        {'vehiculos': vehiculos}
    )


@login_required
@permission_required(
    'parqueadero.add_vehiculo',
    raise_exception=True
)
def crear_vehiculo(request):

    clientes = Cliente.objects.all().order_by('nombre')

    if request.method == 'POST':

        cliente = get_object_or_404(
            Cliente,
            id=request.POST.get('cliente')
        )

        Vehiculo.objects.create(
            cliente=cliente,
            placa=request.POST.get('placa'),
            tipo_vehiculo=request.POST.get('tipo_vehiculo'),
            marca=request.POST.get('marca'),
            color=request.POST.get('color')
        )

        return redirect('lista_vehiculos')

    return render(
        request,
        'vehiculos/crear_vehiculo.html',
        {'clientes': clientes}
    )


@login_required
@permission_required(
    'parqueadero.change_vehiculo',
    raise_exception=True
)
def editar_vehiculo(request, id):

    vehiculo = get_object_or_404(
        Vehiculo,
        id=id
    )

    clientes = Cliente.objects.all().order_by('nombre')

    if request.method == 'POST':

        vehiculo.cliente = get_object_or_404(
            Cliente,
            id=request.POST.get('cliente')
        )

        vehiculo.placa = request.POST.get('placa')
        vehiculo.tipo_vehiculo = request.POST.get('tipo_vehiculo')
        vehiculo.marca = request.POST.get('marca')
        vehiculo.color = request.POST.get('color')

        vehiculo.save()

        return redirect('lista_vehiculos')

    return render(
        request,
        'vehiculos/editar_vehiculo.html',
        {
            'vehiculo': vehiculo,
            'clientes': clientes
        }
    )


@login_required
@permission_required(
    'parqueadero.delete_vehiculo',
    raise_exception=True
)
def eliminar_vehiculo(request, id):

    vehiculo = get_object_or_404(
        Vehiculo,
        id=id
    )

    if request.method == 'POST':

        vehiculo.delete()

        return redirect('lista_vehiculos')

    return render(
        request,
        'vehiculos/eliminar_vehiculo.html',
        {'vehiculo': vehiculo}
    )


# =========================================================
# REGISTROS
# =========================================================

@login_required
def lista_registros(request):

    registros = Registro.objects.select_related(
        'vehiculo',
        'vehiculo__cliente',
        'espacio',
        'tarifa'
    ).order_by('-fecha_entrada')

    placa = request.GET.get('placa')
    estado = request.GET.get('estado')

    if placa:
        registros = registros.filter(
            vehiculo__placa__icontains=placa
        )

    if estado:
        registros = registros.filter(
            estado=estado
        )

    return render(
        request,
        'registros/lista_registros.html',
        {
            'registros': registros,
            'placa': placa,
            'estado': estado
        }
    )


@login_required
def registrar_entrada(request):

    vehiculos = Vehiculo.objects.select_related(
        'cliente'
    ).order_by('placa')

    tarifas = Tarifa.objects.all().order_by(
        'tipo_vehiculo',
        'tipo_cobro'
    )

    if request.method == 'POST':

        vehiculo_id = request.POST.get('vehiculo')
        tarifa_id = request.POST.get('tarifa')

        vehiculo = get_object_or_404(
            Vehiculo,
            id=vehiculo_id
        )

        existe = Registro.objects.filter(
            vehiculo=vehiculo,
            estado='ACTIVO'
        ).exists()

        if existe:

            return render(
                request,
                'registros/entrada.html',
                {
                    'vehiculos': vehiculos,
                    'tarifas': tarifas,
                    'error': (
                        f'El vehículo {vehiculo.placa} '
                        'ya tiene un ingreso activo.'
                    )
                }
            )

        resultado = asignar_espacio(
            vehiculo_id,
            tarifa_id
        )

        if not resultado:

            return render(
                request,
                'registros/entrada.html',
                {
                    'vehiculos': vehiculos,
                    'tarifas': tarifas,
                    'error': (
                        f'No hay cupos disponibles '
                        f'para {vehiculo.tipo_vehiculo}.'
                    )
                }
            )

        return redirect('lista_registros')

    return render(
        request,
        'registros/entrada.html',
        {
            'vehiculos': vehiculos,
            'tarifas': tarifas
        }
    )


@login_required
def registrar_salida(request, id):

    registro = liberar_espacio(id)

    registro = Registro.objects.select_related(
        'vehiculo',
        'vehiculo__cliente',
        'espacio',
        'tarifa'
    ).get(
        id=registro.id
    )

    return render(
        request,
        'registros/comprobante_salida.html',
        {'registro': registro}
    )


# =========================================================
# ESPACIOS
# =========================================================

@login_required
def lista_espacios(request):

    espacios = Espacio.objects.all().order_by(
        'tipo_vehiculo',
        'numero'
    )

    return render(
        request,
        'espacios/lista_espacios.html',
        {'espacios': espacios}
    )


# =========================================================
# TARIFAS
# =========================================================

@login_required
def lista_tarifas(request):

    tarifas = Tarifa.objects.all().order_by(
        'tipo_vehiculo',
        'tipo_cobro'
    )

    return render(
        request,
        'tarifas/lista_tarifas.html',
        {'tarifas': tarifas}
    )


@login_required
@permission_required(
    'parqueadero.add_tarifa',
    raise_exception=True
)
def crear_tarifa(request):

    if request.method == 'POST':

        Tarifa.objects.create(
            tipo_vehiculo=request.POST.get('tipo_vehiculo'),
            tipo_cobro=request.POST.get('tipo_cobro'),
            valor=request.POST.get('valor')
        )

        return redirect('lista_tarifas')

    return render(
        request,
        'tarifas/crear_tarifa.html'
    )


@login_required
@permission_required(
    'parqueadero.change_tarifa',
    raise_exception=True
)
def editar_tarifa(request, id):

    tarifa = get_object_or_404(
        Tarifa,
        id=id
    )

    if request.method == 'POST':

        tarifa.tipo_vehiculo = request.POST.get(
            'tipo_vehiculo'
        )

        tarifa.tipo_cobro = request.POST.get(
            'tipo_cobro'
        )

        tarifa.valor = request.POST.get(
            'valor'
        )

        tarifa.save()

        return redirect('lista_tarifas')

    return render(
        request,
        'tarifas/editar_tarifa.html',
        {'tarifa': tarifa}
    )


@login_required
@permission_required(
    'parqueadero.delete_tarifa',
    raise_exception=True
)
def eliminar_tarifa(request, id):

    tarifa = get_object_or_404(
        Tarifa,
        id=id
    )

    if request.method == 'POST':

        tarifa.delete()

        return redirect('lista_tarifas')

    return render(
        request,
        'tarifas/eliminar_tarifa.html',
        {'tarifa': tarifa}
    )


# =========================================================
# CONFIGURACIÓN - USUARIOS
# =========================================================

@login_required
@permission_required(
    'auth.view_user',
    raise_exception=True
)
def lista_usuarios(request):

    usuarios = User.objects.prefetch_related(
        'groups'
    ).all().order_by('username')

    return render(
        request,
        'configuracion/lista_usuarios.html',
        {
            'usuarios': usuarios
        }
    )


@login_required
@permission_required(
    'auth.add_user',
    raise_exception=True
)
def crear_usuario(request):

    grupos = Group.objects.all().order_by('name')

    if request.method == 'POST':

        username = request.POST.get(
            'username',
            ''
        ).strip()

        email = request.POST.get(
            'email',
            ''
        ).strip()

        password = request.POST.get(
            'password',
            ''
        )

        password_confirm = request.POST.get(
            'password_confirm',
            ''
        )

        grupo_id = request.POST.get(
            'grupo'
        )

        errores = []

        # =================================================
        # VALIDAR NOMBRE DE USUARIO
        # =================================================

        if not username:

            errores.append(
                'El nombre de usuario es obligatorio.'
            )

        elif User.objects.filter(
            username=username
        ).exists():

            errores.append(
                'El nombre de usuario ya existe.'
            )

        # =================================================
        # VALIDAR CORREO
        # =================================================

        if not email:

            errores.append(
                'El correo electrónico es obligatorio.'
            )

        elif User.objects.filter(
            email=email
        ).exists():

            errores.append(
                'El correo electrónico ya está registrado.'
            )

        # =================================================
        # VALIDAR ROL
        # =================================================

        grupo = None

        if not grupo_id:

            errores.append(
                'Debe seleccionar un rol para el usuario.'
            )

        else:

            try:

                grupo = Group.objects.get(
                    id=grupo_id
                )

            except Group.DoesNotExist:

                errores.append(
                    'El rol seleccionado no es válido.'
                )

        # =================================================
        # VALIDAR CONTRASEÑA
        # =================================================

        if not password:

            errores.append(
                'La contraseña es obligatoria.'
            )

        elif password != password_confirm:

            errores.append(
                'Las contraseñas no coinciden.'
            )

        else:

            try:

                validate_password(
                    password
                )

            except ValidationError as e:

                errores.extend(
                    e.messages
                )

        # =================================================
        # SI EXISTEN ERRORES
        # =================================================

        if errores:

            return render(
                request,
                'configuracion/crear_usuario.html',
                {
                    'grupos': grupos,
                    'errores': errores,
                    'username': username,
                    'email': email,
                    'grupo_seleccionado': grupo_id,
                }
            )

        # =================================================
        # CREAR USUARIO
        # =================================================

        usuario = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        usuario.is_active = True
        usuario.save()

        # =================================================
        # ASIGNAR ROL OBLIGATORIO
        # =================================================

        usuario.groups.add(
            grupo
        )

        return redirect(
            'lista_usuarios'
        )

    return render(
        request,
        'configuracion/crear_usuario.html',
        {
            'grupos': grupos
        }
    )


@login_required
@permission_required(
    'auth.change_user',
    raise_exception=True
)
def editar_usuario(request, id):

    usuario = get_object_or_404(
        User,
        id=id
    )

    grupos = Group.objects.all().order_by(
        'name'
    )

    if request.method == 'POST':

        email = request.POST.get(
            'email',
            ''
        ).strip()

        grupo_id = request.POST.get(
            'grupo'
        )

        # =================================================
        # VALIDAR ROL
        # =================================================

        if not grupo_id:

            return render(
                request,
                'configuracion/editar_usuario.html',
                {
                    'usuario': usuario,
                    'grupos': grupos,
                    'grupo_actual': usuario.groups.first(),
                    'error': 'Debe seleccionar un rol para el usuario.'
                }
            )

        grupo = get_object_or_404(
            Group,
            id=grupo_id
        )

        # =================================================
        # ACTUALIZAR DATOS
        # =================================================

        usuario.email = email

        usuario.is_active = (
            request.POST.get('is_active') == 'on'
        )

        usuario.save()

        # =================================================
        # ACTUALIZAR ROL
        # =================================================

        usuario.groups.clear()

        usuario.groups.add(
            grupo
        )

        return redirect(
            'lista_usuarios'
        )

    grupo_actual = usuario.groups.first()

    return render(
        request,
        'configuracion/editar_usuario.html',
        {
            'usuario': usuario,
            'grupos': grupos,
            'grupo_actual': grupo_actual
        }
    )


# =========================================================
# CAMBIAR CONTRASEÑA DE USUARIO
# =========================================================

@login_required
@permission_required(
    'auth.change_user',
    raise_exception=True
)
def cambiar_password_usuario(request, id):

    usuario = get_object_or_404(
        User,
        id=id
    )

    if request.method == 'POST':

        password = request.POST.get(
            'password',
            ''
        )

        password_confirm = request.POST.get(
            'password_confirm',
            ''
        )

        errores = []

        # =================================================
        # VALIDAR CONTRASEÑA
        # =================================================

        if not password:

            errores.append(
                'La nueva contraseña es obligatoria.'
            )

        elif password != password_confirm:

            errores.append(
                'Las contraseñas no coinciden.'
            )

        else:

            try:

                validate_password(
                    password,
                    usuario
                )

            except ValidationError as e:

                errores.extend(
                    e.messages
                )

        # =================================================
        # MOSTRAR ERRORES
        # =================================================

        if errores:

            return render(
                request,
                'configuracion/cambiar_password.html',
                {
                    'usuario': usuario,
                    'errores': errores
                }
            )

        # =================================================
        # CAMBIAR CONTRASEÑA
        # =================================================

        usuario.set_password(
            password
        )

        usuario.save()

        return redirect(
            'lista_usuarios'
        )

    return render(
        request,
        'configuracion/cambiar_password.html',
        {
            'usuario': usuario
        }
    )


# =========================================================
# CONFIGURACIÓN - ROLES
# =========================================================

@login_required
@permission_required(
    'auth.view_group',
    raise_exception=True
)
def lista_roles(request):

    roles = Group.objects.all().order_by(
        'name'
    )

    return render(
        request,
        'configuracion/lista_roles.html',
        {
            'roles': roles
        }
    )


@login_required
@permission_required(
    'auth.change_group',
    raise_exception=True
)
def editar_rol(request, id):

    rol = get_object_or_404(
        Group,
        id=id
    )

    permisos = Permission.objects.exclude(
        content_type__app_label__in=[
            'admin',
            'auth',
            'contenttypes'
        ]
    )

    if request.method == 'POST':

        permisos_ids = request.POST.getlist(
            'permisos'
        )

        rol.permissions.clear()

        rol.permissions.set(
            permisos_ids
        )

        return redirect(
            'lista_roles'
        )

    return render(
        request,
        'configuracion/editar_rol.html',
        {
            'rol': rol,
            'permisos': permisos
        }
    )





