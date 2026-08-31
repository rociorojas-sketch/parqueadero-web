from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Rutas principales del sistema
    path('', include('parqueadero.urls')),

    # API REST
    path('api/', include('parqueadero.api_urls')),
]
