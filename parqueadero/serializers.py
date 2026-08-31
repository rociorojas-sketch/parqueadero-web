from rest_framework import serializers

from .models import Cliente, Vehiculo, Espacio, Tarifa, Registro


# =========================
# SERIALIZER DE CLIENTES
# =========================

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = [
            'id',
            'nombre',
            'documento',
            'telefono',
            'correo',
        ]


# =========================
# SERIALIZER DE VEHÍCULOS
# =========================

class VehiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehiculo
        fields = [
            'id',
            'cliente',
            'placa',
            'tipo_vehiculo',
            'marca',
            'color',
        ]


# =========================
# SERIALIZER DE ESPACIOS
# =========================

class EspacioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Espacio
        fields = [
            'id',
            'numero',
            'tipo_vehiculo',
            'estado',
        ]


# =========================
# SERIALIZER DE TARIFAS
# =========================

class TarifaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tarifa
        fields = [
            'id',
            'tipo_vehiculo',
            'tipo_cobro',
            'valor',
        ]
# =========================
# SERIALIZER DE REGISTROS
# =========================

class RegistroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Registro
        fields = [
            'id',
            'vehiculo',
            'espacio',
            'tarifa',
            'fecha_entrada',
            'fecha_salida',
            'valor',
            'estado',
        ]