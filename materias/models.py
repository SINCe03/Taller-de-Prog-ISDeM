from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Materia(models.Model):
    CUATRIMESTRE_CHOICES = [
        ('1C', 'Primer cuatrimestre'),
        ('2C', 'Segundo cuatrimestre'),
        ('AN', 'Anual'),
    ]

    nombre       = models.CharField(max_length=100)
    codigo       = models.CharField(max_length=20, unique=True)
    docente      = models.CharField(max_length=100)
    cuatrimestre = models.CharField(max_length=2, choices=CUATRIMESTRE_CHOICES, default='1C')
    cupo         = models.PositiveIntegerField(null=True, blank=True, help_text='Dejar vacío si no hay limite de cupo')

    alumnos = models.ManyToManyField(
        'alumnos.Alumno',
        through='Inscripcion',
        related_name='materias',
        blank=True,
    )

    class Meta:
        verbose_name        = 'Materia'
        verbose_name_plural = 'Materias'
        ordering            = ['nombre']

    def __str__(self):
        return f'{self.codigo} - {self.nombre}'


class Inscripcion(models.Model):
    CONDICION_CHOICES = [
        ('regular', 'Regular'),
        ('libre', 'Libre'),
        ('promocionado', 'Promocionado'),
    ]

    alumno            = models.ForeignKey('alumnos.Alumno', on_delete=models.CASCADE, related_name='inscripciones')
    materia           = models.ForeignKey(Materia, on_delete=models.CASCADE, related_name='inscripciones')
    fecha_inscripcion = models.DateTimeField(auto_now_add=True)
    condicion         = models.CharField(max_length=20, choices=CONDICION_CHOICES, default='regular')
    nota_final        = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[
            MinValueValidator(1, message='La nota mínima es 1.'),
            MaxValueValidator(10, message='La nota máxima es 10.'),
        ]
    )

    class Meta:
        verbose_name        = 'Inscripcion'
        verbose_name_plural = 'Inscripciones'
        ordering            = ['-fecha_inscripcion']
        constraints = [
            models.UniqueConstraint(fields=['alumno', 'materia'], name='una_inscripcion_por_alumno_y_materia')
        ]

    def __str__(self):
        return f'{self.alumno} en {self.materia}'
