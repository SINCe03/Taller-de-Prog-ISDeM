from django import forms
from .models import Materia, Inscripcion
from alumnos.models import Alumno


class MateriaModelForm(forms.ModelForm):
    """
    ModelForm para alta y edición de materias, mismo enfoque que
    AlumnoModelForm: los campos y sus validaciones salen directo
    del modelo Materia.
    """

    class Meta:
        model = Materia
        fields = ['nombre', 'codigo', 'docente', 'cuatrimestre', 'cupo']
        widgets = {
            'nombre':       forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de la materia'}),
            'codigo':       forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: PROG101'}),
            'docente':      forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Docente a cargo'}),
            'cuatrimestre': forms.Select(attrs={'class': 'form-control'}),
            'cupo':         forms.NumberInput(attrs={'min': 1, 'class': 'form-control', 'placeholder': 'Opcional'}),
        }
        labels = {
            'nombre':       'Nombre',
            'codigo':       'Código',
            'docente':      'Docente',
            'cuatrimestre': 'Cuatrimestre',
            'cupo':         'Cupo (opcional)',
        }


class InscripcionForm(forms.ModelForm):
    """
    Form para inscribir un alumno a una materia puntual. La materia
    se fija desde la vista (viene de la URL), así que aca solo se
    elige el alumno y la condición inicial.

    Recibe la materia por parametro (no por Meta) para armar el
    queryset del campo alumno: alumnos activos que todavía NO esten
    inscriptos en esa materia, así el desplegable no ofrece a alguien
    que ya está anotado.
    """

    alumno = forms.ModelChoiceField(
        queryset=Alumno.objects.none(),
        widget=forms.Select(attrs={'class': 'form-control'}),
        label='Alumno',
    )

    class Meta:
        model = Inscripcion
        fields = ['alumno', 'condicion']
        widgets = {
            'condicion': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'condicion': 'Condicion inicial',
        }

    def __init__(self, *args, materia=None, **kwargs):
        super().__init__(*args, **kwargs)
        alumnos_disponibles = Alumno.objects.filter(activo=True)
        if materia is not None:
            alumnos_disponibles = alumnos_disponibles.exclude(inscripciones__materia=materia)
        self.fields['alumno'].queryset = alumnos_disponibles.order_by('apellido', 'nombre')


class EditarInscripcionForm(forms.ModelForm):
    """
    Form más chico para cuando la materia ya se curso: actualizar la
    condicion del alumno y cargarle la nota final.
    """

    class Meta:
        model = Inscripcion
        fields = ['condicion', 'nota_final']
        widgets = {
            'condicion':  forms.Select(attrs={'class': 'form-control'}),
            'nota_final': forms.NumberInput(attrs={'min': 1, 'max': 10, 'step': '0.01', 'class': 'form-control'}),
        }
        labels = {
            'condicion':  'Condicion',
            'nota_final': 'Nota final',
        }
