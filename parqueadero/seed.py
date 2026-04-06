from .models import Espacio

def crear_espacios():
    for i in range(1, 6):
        Espacio.objects.create(numero=f'A{i}', tipo_vehiculo='Moto', estado='DISPONIBLE')

    for i in range(1, 6):
        Espacio.objects.create(numero=f'B{i}', tipo_vehiculo='Carro', estado='DISPONIBLE')

    print("Espacios creados correctamente")