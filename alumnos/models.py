from django.db import models
from django.core.validators import MinValueValidator


class Alumno(models.Model):
    nombre     = models.CharField(max_length=100)
    apellido   = models.CharField(max_length=100)
    email      = models.EmailField(unique=True)
    legajo     = models.IntegerField(
        unique=True,
        validators=[MinValueValidator(1, message="El legajo debe ser un numero positivo.")]
    )
    activo     = models.BooleanField(default=True)
    fecha_alta = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name        = 'Alumno'
        verbose_name_plural = 'Alumnos'
        ordering            = ['apellido', 'nombre']

    def __str__(self):
        return f'{self.apellido}, {self.nombre} (Legajo: {self.legajo})'