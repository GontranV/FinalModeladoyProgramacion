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
    # Crea una nueva tarea en un post-it 
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        descripcion = request.POST.get('descripcion')
        prioridad = request.POST.get('prioridad')

        # Se separan los campos de fecha y hora 
        fecha_dia_str = request.POST.get('fecha_dia')
        fecha_hora_str = request.POST.get('fecha_hora')

        if titulo:
            # si no se pone hora, se pone la hora del dispostivo
            fecha_final = timezone.now()

            if fecha_dia_str:
                # El usuario ha especificado una fecha y hora
                if fecha_hora_str:
                    fecha_str_completa = f"{fecha_dia_str} {fecha_hora_str}"
                    try:
                        fecha_final = datetime.strptime(
                            fecha_str_completa, "%Y-%m-%d %H:%M"
                        )
                    except ValueError:
                        pass
                else:
                    # Solo se asigna una fecha, la hora se pone a las 23:59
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

    # Llamada al metodo GET para mostrar las tareas
    query = request.GET.get('buscar')

   
    if query:
        tareas = Tarea.objects.filter(
            Q(titulo__icontains=query) | Q(descripcion__icontains=query)
        ).order_by('fecha')
    else:
        # Muestra todas las tareas ordenadas por fecha si no hay una búsqueda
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