from datetime import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.db.models import Q
from .models import Tarea


def index(request):
    """
    Vista principal para listar tareas y crear nuevas.

    Maneja dos flujos principales:
    1. POST: Procesa el formulario para crear una nueva tarea.
    2. GET: Muestra la lista de tareas, con opción de filtrado por búsqueda.

    Args:
        request: Objeto HttpRequest.

    Returns:
        HttpResponse: Renderiza la plantilla 'tareas/index.html' con la lista
        de tareas o redirecciona a 'index' tras una creación exitosa.
    """
    # --- 1. Procesamiento de formulario (Crear Tarea) ---
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        descripcion = request.POST.get('descripcion')
        prioridad = request.POST.get('prioridad')

        # Captura de fecha y hora por separado desde el formulario
        fecha_dia_str = request.POST.get('fecha_dia')
        fecha_hora_str = request.POST.get('fecha_hora')

        if titulo:
            # Por defecto, usamos la hora actual si falla el parseo
            fecha_final = timezone.now()

            if fecha_dia_str:
                if fecha_hora_str:
                    # Caso: Usuario especifica fecha y hora exacta
                    fecha_str_completa = f"{fecha_dia_str} {fecha_hora_str}"
                    try:
                        fecha_final = datetime.strptime(
                            fecha_str_completa, "%Y-%m-%d %H:%M"
                        )
                    except ValueError:
                        pass
                else:
                    # Caso: Usuario solo especifica fecha (asignamos final del día)
                    fecha_str_completa = f"{fecha_dia_str} 23:59"
                    try:
                        fecha_final = datetime.strptime(
                            fecha_str_completa, "%Y-%m-%d %H:%M"
                        )
                    except ValueError:
                        pass

            Tarea.objects.create(
                titulo=titulo,
                descripcion=descripcion,
                prioridad=prioridad,
                fecha=fecha_final
            )
        return redirect('index')

    # --- 2. Listado y Búsqueda (GET) ---
    query = request.GET.get('buscar')

    if query:
        # Filtra tareas que contengan el texto en título o descripción
        tareas = Tarea.objects.filter(
            Q(titulo__icontains=query) | Q(descripcion__icontains=query)
        ).order_by('fecha')
    else:
        # Muestra todas las tareas ordenadas por fecha si no hay búsqueda
        tareas = Tarea.objects.all().order_by('fecha')

    return render(request, 'tareas/index.html', {'tareas': tareas})


def eliminar_tarea(request, tarea_id):
    """
    Elimina una tarea específica basada en su ID.

    Args:
        request: Objeto HttpRequest.
        tarea_id (int): Identificador único de la tarea a eliminar.

    Returns:
        HttpResponseRedirect: Redirecciona a la vista 'index'.
    """
    tarea = get_object_or_404(Tarea, id=tarea_id)
    tarea.delete()
    return redirect('index')


def completar_tarea(request, tarea_id):
    """
    Marca una tarea específica como completada.

    Args:
        request: Objeto HttpRequest.
        tarea_id (int): Identificador único de la tarea a modificar.

    Returns:
        HttpResponseRedirect: Redirecciona a la vista 'index'.
    """
    tarea = get_object_or_404(Tarea, id=tarea_id)
    tarea.completada = True
    tarea.save()
    return redirect('index')