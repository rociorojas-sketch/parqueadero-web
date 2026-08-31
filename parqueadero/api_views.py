from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .services import asignar_espacio, liberar_espacio

from .models import (
    Cliente,
    Vehiculo,
    Espacio,
    Tarifa,
    Registro,
)

from .serializers import (
    ClienteSerializer,
    VehiculoSerializer,
    EspacioSerializer,
    TarifaSerializer,
    RegistroSerializer,
)


# =========================================================
# API DE CLIENTES
# =========================================================

@api_view(['GET', 'POST'])
def clientes_api(request):

    # GET: listar todos los clientes
    if request.method == 'GET':

        clientes = Cliente.objects.all().order_by('nombre')

        serializer = ClienteSerializer(
            clientes,
            many=True
        )

        return Response(serializer.data)

    # POST: crear un nuevo cliente
    if request.method == 'POST':

        serializer = ClienteSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# =========================================================
# API DE CLIENTE INDIVIDUAL
# =========================================================

@api_view(['GET', 'PUT', 'DELETE'])
def cliente_api(request, id):

    try:

        cliente = Cliente.objects.get(
            id=id
        )

    except Cliente.DoesNotExist:

        return Response(
            {
                'error': 'Cliente no encontrado'
            },
            status=status.HTTP_404_NOT_FOUND
        )

    # GET
    if request.method == 'GET':

        serializer = ClienteSerializer(
            cliente
        )

        return Response(
            serializer.data
        )

    # PUT
    if request.method == 'PUT':

        serializer = ClienteSerializer(
            cliente,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # DELETE
    if request.method == 'DELETE':

        cliente.delete()

        return Response(
            {
                'mensaje': 'Cliente eliminado correctamente'
            },
            status=status.HTTP_204_NO_CONTENT
        )


# =========================================================
# API DE VEHÍCULOS
# =========================================================

@api_view(['GET', 'POST'])
def vehiculos_api(request):

    # GET: listar vehículos
    if request.method == 'GET':

        vehiculos = Vehiculo.objects.select_related(
            'cliente'
        ).order_by('placa')

        serializer = VehiculoSerializer(
            vehiculos,
            many=True
        )

        return Response(
            serializer.data
        )

    # POST: crear vehículo
    if request.method == 'POST':

        serializer = VehiculoSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# =========================================================
# API DE VEHÍCULO INDIVIDUAL
# =========================================================

@api_view(['GET', 'PUT', 'DELETE'])
def vehiculo_api(request, id):

    try:

        vehiculo = Vehiculo.objects.get(
            id=id
        )

    except Vehiculo.DoesNotExist:

        return Response(
            {
                'error': 'Vehículo no encontrado'
            },
            status=status.HTTP_404_NOT_FOUND
        )

    # GET
    if request.method == 'GET':

        serializer = VehiculoSerializer(
            vehiculo
        )

        return Response(
            serializer.data
        )

    # PUT
    if request.method == 'PUT':

        serializer = VehiculoSerializer(
            vehiculo,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # DELETE
    if request.method == 'DELETE':

        vehiculo.delete()

        return Response(
            {
                'mensaje': 'Vehículo eliminado correctamente'
            },
            status=status.HTTP_204_NO_CONTENT
        )


# =========================================================
# API DE ESPACIOS
# =========================================================

@api_view(['GET'])
def espacios_api(request):

    espacios = Espacio.objects.all().order_by(
        'numero'
    )

    serializer = EspacioSerializer(
        espacios,
        many=True
    )

    return Response(
        serializer.data
    )


# =========================================================
# API DE TARIFAS
# =========================================================

@api_view(['GET', 'POST'])
def tarifas_api(request):

    # GET: listar tarifas
    if request.method == 'GET':

        tarifas = Tarifa.objects.all().order_by(
            'tipo_vehiculo'
        )

        serializer = TarifaSerializer(
            tarifas,
            many=True
        )

        return Response(
            serializer.data
        )

    # POST: crear tarifa
    if request.method == 'POST':

        serializer = TarifaSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# =========================================================
# API DE TARIFA INDIVIDUAL
# =========================================================

@api_view(['GET', 'PUT', 'DELETE'])
def tarifa_api(request, id):

    try:

        tarifa = Tarifa.objects.get(
            id=id
        )

    except Tarifa.DoesNotExist:

        return Response(
            {
                'error': 'Tarifa no encontrada'
            },
            status=status.HTTP_404_NOT_FOUND
        )

    # GET
    if request.method == 'GET':

        serializer = TarifaSerializer(
            tarifa
        )

        return Response(
            serializer.data
        )

    # PUT
    if request.method == 'PUT':

        serializer = TarifaSerializer(
            tarifa,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # DELETE
    if request.method == 'DELETE':

        tarifa.delete()

        return Response(
            {
                'mensaje': 'Tarifa eliminada correctamente'
            },
            status=status.HTTP_204_NO_CONTENT
        )


# =========================================================
# API DE REGISTROS
# =========================================================

@api_view(['GET'])
def registros_api(request):

    registros = Registro.objects.all().order_by(
        '-fecha_entrada'
    )

    serializer = RegistroSerializer(
        registros,
        many=True
    )

    return Response(
        serializer.data
    )


# =========================================================
# API DE ENTRADA
# =========================================================

@api_view(['POST'])
def registrar_entrada_api(request):

    vehiculo_id = request.data.get(
        'vehiculo_id'
    )

    tarifa_id = request.data.get(
        'tarifa_id'
    )

    # Validar datos recibidos
    if not vehiculo_id or not tarifa_id:

        return Response(
            {
                'error': (
                    'Debe enviar vehiculo_id y tarifa_id'
                )
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    # Crear registro y asignar espacio
    try:

        registro = asignar_espacio(
            vehiculo_id,
            tarifa_id
        )

    except Vehiculo.DoesNotExist:

        return Response(
            {
                'error': 'Vehículo no encontrado'
            },
            status=status.HTTP_404_NOT_FOUND
        )

    except Tarifa.DoesNotExist:

        return Response(
            {
                'error': 'Tarifa no encontrada'
            },
            status=status.HTTP_404_NOT_FOUND
        )

    # No hay espacio disponible
    if registro is None:

        return Response(
            {
                'error': (
                    'No hay espacios disponibles '
                    'para este tipo de vehículo'
                )
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    serializer = RegistroSerializer(
        registro
    )

    return Response(
        serializer.data,
        status=status.HTTP_201_CREATED
    )


# =========================================================
# API DE SALIDA
# =========================================================

@api_view(['POST'])
def registrar_salida_api(request, id):

    try:

        registro = liberar_espacio(
            id
        )

    except Registro.DoesNotExist:

        return Response(
            {
                'error': 'Registro no encontrado'
            },
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = RegistroSerializer(
        registro
    )

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )
