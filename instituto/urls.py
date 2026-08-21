from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('alumnos/', include('alumnos.urls')),
    path('api/', include('alumnos.api_urls')),
    path('materias/', include('materias.urls')),
    path('api/', include('materias.api_urls')),
    
]