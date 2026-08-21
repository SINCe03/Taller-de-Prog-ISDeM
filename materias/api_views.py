from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Materia, Inscripcion
from .serializers import MateriaSerializer, InscripcionSerializer


class MateriaViewSet(viewsets.ModelViewSet):
    """
    ModelViewSet de Materia, mismo patrón que AlumnoViewSet (B5).

    lookup_field = 'codigo' para usar el código de la materia en la
    URL en vez del id interno, igual que AlumnoViewSet usa 'legajo'.
    """
    queryset = Materia.objects.all().order_by('nombre')
    serializer_class = MateriaSerializer
    lookup_field = 'codigo'

    @action(detail=True, methods=['get'])
    def alumnos(self, request, codigo=None):
        """
        Endpoint personalizado: GET /api/materias/<codigo>/alumnos/

        A diferencia de /api/alumnos/activos/ (detail=False, porque
        opera sobre toda la lista), aca detail=True porque el
        endpoint depende de UNA materia puntual.
        """
        materia = self.get_object()
        inscripciones = materia.inscripciones.select_related('alumno')
        serializer = InscripcionSerializer(inscripciones, many=True)
        return Response(serializer.data)


class InscripcionViewSet(viewsets.ModelViewSet):
    """ModelViewSet de Inscripcion, para gestionar inscripciones directo por la API."""
    queryset = Inscripcion.objects.all().order_by('-fecha_inscripcion')
    serializer_class = InscripcionSerializer
