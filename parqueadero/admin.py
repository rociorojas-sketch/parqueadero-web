from django.contrib import admin
from .models import Cliente, Vehiculo, Espacio, Registro, Tarifa

admin.site.register(Cliente)
admin.site.register(Vehiculo)
admin.site.register(Espacio)
admin.site.register(Registro)
admin.site.register(Tarifa)
