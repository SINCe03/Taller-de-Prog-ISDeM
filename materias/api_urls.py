from rest_framework.routers import DefaultRouter
from .api_views import MateriaViewSet, InscripcionViewSet

router = DefaultRouter()
router.register(r'materias', MateriaViewSet, basename='materia')
router.register(r'inscripciones', InscripcionViewSet, basename='inscripcion')

urlpatterns = router.urls
