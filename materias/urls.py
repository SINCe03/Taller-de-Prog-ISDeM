from django.urls import path
from . import views

app_name = 'materias'

urlpatterns = [
    path('', views.lista_materias, name='lista'),
    path('nueva/', views.alta_materia, name='alta'),
    path('<str:codigo>/', views.detalle_materia, name='detalle'),
    path('<str:codigo>/editar/', views.editar_materia, name='editar'),
    path('<str:codigo>/eliminar/', views.baja_materia, name='baja'),
    path('<str:codigo>/inscribir/', views.inscribir_alumno, name='inscribir'),
    path('inscripcion/<int:inscripcion_id>/editar/', views.editar_inscripcion, name='editar_inscripcion'),
    path('inscripcion/<int:inscripcion_id>/eliminar/', views.baja_inscripcion, name='baja_inscripcion'),
]
