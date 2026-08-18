from rest_framework.routers import DefaultRouter
from .api_views import AlumnoViewSet

router = DefaultRouter()
router.register(r'alumnos', AlumnoViewSet, basename='alumno')

urlpatterns = router.urls