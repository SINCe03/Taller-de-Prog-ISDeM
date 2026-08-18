from django import forms
from .models import Alumno


class AlumnoModelForm(forms.ModelForm):
    """
    ModelForm para el alta de alumnos.
    Se generan automáticamente los campos a partir del modelo Alumno,
    y las validaciones (email único, legajo único y positivo) se heredan
    directamente del modelo sin tener que repetirlas acá.
    """

    class Meta:
        model = Alumno
        fields = ['nombre', 'apellido', 'email', 'legajo', 'activo']
        widgets = {
            'nombre':   forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellido'}),
            'email':    forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@ejemplo.com'}),
            'legajo':   forms.NumberInput(attrs={'min': 1, 'class': 'form-control'}),
            'activo':   forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'nombre':   'Nombre',
            'apellido': 'Apellido',
            'email':    'Correo electrónico',
            'legajo':   'Número de legajo',
            'activo':   '¿Alumno activo?',
        }
