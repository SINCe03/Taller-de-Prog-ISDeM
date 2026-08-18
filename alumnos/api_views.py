from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Alumno
from .serializers import AlumnoSerializer


class AlumnoViewSet(viewsets.ModelViewSet):
    """
    ModelViewSet del modelo Alumno (B5).

    Un ModelViewSet agrupa en una sola clase las 5 operaciones CRUD
    que en una APIView tendríamos que escribir a mano (get, post, put,
    delete, y la lista). DRF las genera automáticamente a partir de
    'queryset' y 'serializer_class':

        GET    /api/alumnos/          -> list()
        POST   /api/alumnos/          -> create()
        GET    /api/alumnos/1001/     -> retrieve()
        PUT    /api/alumnos/1001/     -> update()
        PATCH  /api/alumnos/1001/     -> partial_update()
        DELETE /api/alumnos/1001/     -> destroy()

    lookup_field = 'legajo' hace que esas URLs usen el legajo del
    alumno en lugar del id interno de la base de datos, igual que
    hacíamos en las vistas normales con get_object_or_404(legajo=...).
    """
    queryset = Alumno.objects.all().order_by('apellido', 'nombre')
    serializer_class = AlumnoSerializer
    lookup_field = 'legajo'

    @action(detail=False, methods=['get'])
    def activos(self, request):
        """
        Endpoint personalizado: GET /api/alumnos/activos/

        @action con detail=False agrega una ruta extra al ViewSet que
        no es parte del CRUD estándar; no opera sobre UN alumno sino
        sobre la lista completa, por eso no recibe legajo como parámetro.
        """
        alumnos_activos = Alumno.objects.filter(activo=True).order_by('apellido', 'nombre')
        serializer = self.get_serializer(alumnos_activos, many=True)
        return Response(serializer.data)
