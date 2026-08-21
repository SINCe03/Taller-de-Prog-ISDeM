from django.contrib import admin
from .models import Materia, Inscripcion


@admin.register(Materia)
class MateriaAdmin(admin.ModelAdmin):
    list_display = ['codigo', 'nombre', 'docente', 'cuatrimestre']


admin.site.register(Inscripcion)
