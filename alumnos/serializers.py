from rest_framework import serializers
from .models import Alumno


class AlumnoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alumno
        fields = ['id', 'nombre', 'apellido', 'email','legajo', 'activo', 'fecha_alta']
        read_only_fields = ['fecha_alta']