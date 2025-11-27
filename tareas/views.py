from django.shortcuts import render, redirect, get_object_or_404
from .models import Tarea
from django.utils import timezone
from datetime import datetime
from django.db.models import Q

def index(request):
    # --- 1. AGREGAR TAREA (POST) ---
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        descripcion = request.POST.get('descripcion')
        prioridad = request.POST.get('prioridad')
        
        # Capturamos fecha y hora por separado
        fecha_dia_str = request.POST.get('fecha_dia')
        fecha_hora_str = request.POST.get('fecha_hora')

        if titulo:
            fecha_final = timezone.now()

            if fecha_dia_str:
                if fecha_hora_str:
                    fecha_str_completa = f"{fecha_dia_str} {fecha_hora_str}"
                    try:
                        fecha_final = datetime.strptime(fecha_str_completa, "%Y-%m-%d %H:%M")
                    except ValueError:
                        pass 
                else:
                    # Si no hay hora, ponemos final del día
                    fecha_str_completa = f"{fecha_dia_str} 23:59"
                    try:
                        fecha_final = datetime.strptime(fecha_str_completa, "%Y-%m-%d %H:%M")
                    except ValueError:
                        pass

            Tarea.objects.create(
                titulo=titulo,
                descripcion=descripcion,
                prioridad=prioridad,
                fecha=fecha_final
            )
        return redirect('index')

    # --- 2. BUSCAR Y LISTAR (GET) ---
    query = request.GET.get('buscar')
    
    if query:
        # Filtramos por título O descripción
        tareas = Tarea.objects.filter(
            Q(titulo__icontains=query) | Q(descripcion__icontains=query)
        ).order_by('fecha')
    else:
        # Si no buscan nada, mostramos todas ordenadas por fecha
        tareas = Tarea.objects.all().order_by('fecha')

    return render(request, 'tareas/index.html', {'tareas': tareas})

# --- ACCIONES BÁSICAS ---

def eliminar_tarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, id=tarea_id)
    tarea.delete()
    return redirect('index')

def completar_tarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, id=tarea_id)
    tarea.completada = True
    tarea.save()
    return redirect('index')