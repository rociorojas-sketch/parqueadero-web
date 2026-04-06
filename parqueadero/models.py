from django.db import models


class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    documento = models.CharField(max_length=50, unique=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    correo = models.EmailField(blank=True, null=True)

    def __str__(self):
        return self.nombre


class Vehiculo(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='vehiculos')
    placa = models.CharField(max_length=10, unique=True)
    tipo_vehiculo = models.CharField(max_length=50)
    marca = models.CharField(max_length=50, blank=True, null=True)
    color = models.CharField(max_length=30)

    def __str__(self):
        return f"{self.placa} - {self.cliente.nombre}"


class Espacio(models.Model):
    numero = models.CharField(max_length=20, unique=True)
    tipo_vehiculo = models.CharField(max_length=50)
    estado = models.CharField(max_length=20, default='DISPONIBLE')

    def __str__(self):
        return f"{self.numero} - {self.tipo_vehiculo} - {self.estado}"


class Registro(models.Model):
    ESTADOS = [
        ('ACTIVO', 'Activo'),
        ('FINALIZADO', 'Finalizado'),
    ]

    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE, related_name='registros')
    espacio = models.ForeignKey(Espacio, on_delete=models.SET_NULL, null=True, blank=True)
    tarifa = models.ForeignKey('Tarifa', on_delete=models.SET_NULL, null=True, blank=True)
    fecha_entrada = models.DateTimeField(auto_now_add=True)
    fecha_salida = models.DateTimeField(blank=True, null=True)
    valor = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='ACTIVO')

    def __str__(self):
        return f"{self.vehiculo.placa} - {self.estado}"


class Tarifa(models.Model):
    TIPO_COBRO_OPCIONES = [
        ('MINUTO', 'Por minuto'),
        ('QUINCENAL', 'Quincenal'),
        ('MENSUAL', 'Mensual'),
    ]

    tipo_vehiculo = models.CharField(max_length=50)
    tipo_cobro = models.CharField(max_length=20, choices=TIPO_COBRO_OPCIONES, default='MINUTO')
    valor = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.tipo_vehiculo} - {self.tipo_cobro} - ${self.valor}"
    
    
    
    
    
    
    


