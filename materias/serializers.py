from rest_framework import serializers
from .models import Materia, Inscripcion


class MateriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Materia
        fields = ['id', 'nombre', 'codigo', 'docente', 'cuatrimestre', 'cupo']


class InscripcionSerializer(serializers.ModelSerializer):
    alumno_nombre  = serializers.CharField(source='alumno.__str__', read_only=True)
    materia_nombre = serializers.CharField(source='materia.__str__', read_only=True)

    class Meta:
        model = Inscripcion
        fields = ['id', 'alumno', 'alumno_nombre', 'materia', 'materia_nombre', 'fecha_inscripcion', 'condicion', 'nota_final']
        read_only_fields = ['fecha_inscripcion']
