from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Count
from .models import Alumno
from .forms import AlumnoModelForm


def lista_alumnos(request):
    """
    Vista de listado con buscador por Q Objects (B1) y estadísticas con aggregate() (B2).
    """
    termino = request.GET.get('q', '').strip()

    # B1 — Buscador con Q Objects
    if termino:
        alumnos = Alumno.objects.filter(
            Q(nombre__icontains=termino) |
            Q(apellido__icontains=termino) |
            Q(email__icontains=termino)
        ).order_by('apellido', 'nombre')
    else:
        alumnos = Alumno.objects.all().order_by('apellido', 'nombre')

    # B2 — Estadísticas con aggregate()
    stats = Alumno.objects.aggregate(
        total=Count('id'),
        activos=Count('id', filter=Q(activo=True)),
        inactivos=Count('id', filter=Q(activo=False)),
    )

    return render(request, 'alumnos/lista.html', {
        'alumnos': alumnos,
        'termino': termino,
        'cantidad': alumnos.count(),
        'total': stats['total'],
        'activos': stats['activos'],
        'inactivos': stats['inactivos'],
    })


def detalle_alumno(request, legajo):
    """
    Vista de detalle. Busca al alumno por legajo (no por id) y devuelve
    un 404 automático si no existe, gracias a get_object_or_404.
    """
    alumno = get_object_or_404(Alumno, legajo=legajo)
    return render(request, 'alumnos/detalle.html', {'alumno': alumno})


@login_required
def alta_alumno(request):
    """
    Vista de alta. Implementa el patrón POST-Redirect-GET:
        GET  -> muestra el formulario vacío.
        POST -> valida los datos; si son correctos, guarda y REDIRIGE
                al listado (evita que un F5 vuelva a enviar el formulario).
                Si no son válidos, vuelve a mostrar el formulario
                con los errores (sin redirigir).
    Protegida con @login_required (B3): solo usuarios autenticados pueden
    dar de alta un alumno nuevo.
    """
    if request.method == 'POST':
        form = AlumnoModelForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Alumno agregado correctamente.')
            return redirect('alumnos:lista')
    else:
        form = AlumnoModelForm()

    return render(request, 'alumnos/alta.html', {'form': form})


@login_required
def editar_alumno(request, legajo):
    """
    Vista de edición. Misma lógica de POST-Redirect-GET que el alta,
    pero parte de una instancia existente (instance=alumno) en lugar
    de un formulario vacío.
    Protegida con @login_required (B3).
    """
    alumno = get_object_or_404(Alumno, legajo=legajo)

    if request.method == 'POST':
        form = AlumnoModelForm(request.POST, instance=alumno)
        if form.is_valid():
            form.save()
            messages.success(request, 'Alumno actualizado correctamente.')
            return redirect('alumnos:detalle', legajo=alumno.legajo)
    else:
        form = AlumnoModelForm(instance=alumno)

    return render(request, 'alumnos/editar.html', {'form': form, 'alumno': alumno})


@login_required
def baja_alumno(request, legajo):
    """
    Vista de baja. Pide confirmación con GET (muestra una página de
    "¿estás seguro?") y recién elimina con POST, para evitar que un
    link o un bot borre un alumno por accidente.
    Protegida con @login_required (B3).
    """
    alumno = get_object_or_404(Alumno, legajo=legajo)

    if request.method == 'POST':
        nombre_completo = f'{alumno.nombre} {alumno.apellido}'
        alumno.delete()
        messages.success(request, f'Alumno {nombre_completo} eliminado correctamente.')
        return redirect('alumnos:lista')

    return render(request, 'alumnos/baja.html', {'alumno': alumno})
