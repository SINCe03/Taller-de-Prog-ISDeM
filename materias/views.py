from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Materia, Inscripcion
from .forms import MateriaModelForm, InscripcionForm, EditarInscripcionForm


def lista_materias(request):
    """
    Listado de materias con buscador por nombre o código, mismo
    patrón que el buscador de alumnos (B1).
    """
    termino = request.GET.get('q', '').strip()

    if termino:
        materias = Materia.objects.filter(
            Q(nombre__icontains=termino) |
            Q(codigo__icontains=termino)
        ).order_by('nombre')
    else:
        materias = Materia.objects.all().order_by('nombre')

    return render(request, 'materias/lista.html', {
        'materias': materias,
        'termino': termino,
        'cantidad': materias.count(),
    })


def detalle_materia(request, codigo):
    """
    Detalle de la materia: sus datos, la lista de alumnos inscriptos
    (accedemos a materia.inscripciones gracias al related_name del
    modelo Inscripcion) y el formulario para sumar un alumno nuevo.
    """
    materia = get_object_or_404(Materia, codigo=codigo)
    inscripciones = materia.inscripciones.select_related('alumno').order_by('alumno__apellido')
    form_inscribir = InscripcionForm(materia=materia)

    return render(request, 'materias/detalle.html', {
        'materia': materia,
        'inscripciones': inscripciones,
        'form_inscribir': form_inscribir,
    })


@login_required
def alta_materia(request):
    """
    Alta de materia. Mismo patrón POST-Redirect-GET que alta_alumno.
    Protegida con @login_required (B3).
    """
    if request.method == 'POST':
        form = MateriaModelForm(request.POST)
        if form.is_valid():
            materia = form.save()
            messages.success(request, 'Materia agregada correctamente.')
            return redirect('materias:detalle', codigo=materia.codigo)
    else:
        form = MateriaModelForm()

    return render(request, 'materias/alta.html', {'form': form})


@login_required
def editar_materia(request, codigo):
    """Edición de materia. Protegida con @login_required (B3)."""
    materia = get_object_or_404(Materia, codigo=codigo)

    if request.method == 'POST':
        form = MateriaModelForm(request.POST, instance=materia)
        if form.is_valid():
            form.save()
            messages.success(request, 'Materia actualizada correctamente.')
            return redirect('materias:detalle', codigo=materia.codigo)
    else:
        form = MateriaModelForm(instance=materia)

    return render(request, 'materias/editar.html', {'form': form, 'materia': materia})


@login_required
def baja_materia(request, codigo):
    """
    Baja de materia. Al borrar la materia se borran en cascada todas
    sus inscripciones (on_delete=CASCADE en Inscripcion.materia).
    Confirmación en dos pasos, igual que baja_alumno. Protegida con
    @login_required (B3).
    """
    materia = get_object_or_404(Materia, codigo=codigo)

    if request.method == 'POST':
        nombre = materia.nombre
        materia.delete()
        messages.success(request, f'Materia {nombre} eliminada correctamente.')
        return redirect('materias:lista')

    return render(request, 'materias/baja.html', {'materia': materia})


@login_required
def inscribir_alumno(request, codigo):
    """
    Inscribe un alumno a la materia. No tiene template propio: el
    formulario vive embebido en detalle_materia.html, así que esta
    vista solo procesa el POST y redirige de vuelta al detalle.
    Protegida con @login_required (B3).
    """
    materia = get_object_or_404(Materia, codigo=codigo)

    if request.method == 'POST':
        form = InscripcionForm(request.POST, materia=materia)
        if form.is_valid():
            inscripcion = form.save(commit=False)
            inscripcion.materia = materia
            inscripcion.save()
            messages.success(request, f'{inscripcion.alumno} inscripto correctamente.')
        else:
            messages.error(request, 'No se pudo inscribir al alumno. Revisá el formulario.')

    return redirect('materias:detalle', codigo=materia.codigo)


@login_required
def editar_inscripcion(request, inscripcion_id):
    """
    Actualiza la condición y/o la nota final de una inscripción ya
    existente. Protegida con @login_required (B3).
    """
    inscripcion = get_object_or_404(Inscripcion, id=inscripcion_id)

    if request.method == 'POST':
        form = EditarInscripcionForm(request.POST, instance=inscripcion)
        if form.is_valid():
            form.save()
            messages.success(request, 'Inscripción actualizada.')
            return redirect('materias:detalle', codigo=inscripcion.materia.codigo)
    else:
        form = EditarInscripcionForm(instance=inscripcion)

    return render(request, 'materias/editar_inscripcion.html', {'form': form, 'inscripcion': inscripcion})


@login_required
def baja_inscripcion(request, inscripcion_id):
    """
    Quita a un alumno de una materia. Sin template propio: se dispara
    desde un mini-form con confirm() de JavaScript en
    detalle_materia.html. Protegida con @login_required (B3).
    """
    inscripcion = get_object_or_404(Inscripcion, id=inscripcion_id)

    if request.method == 'POST':
        codigo = inscripcion.materia.codigo
        alumno = str(inscripcion.alumno)
        inscripcion.delete()
        messages.success(request, f'Se quitó a {alumno} de la materia.')
        return redirect('materias:detalle', codigo=codigo)

    return redirect('materias:detalle', codigo=inscripcion.materia.codigo)
