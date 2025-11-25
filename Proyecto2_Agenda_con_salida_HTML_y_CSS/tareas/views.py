from django.shortcuts import render, redirect, get_object_or_404
from .models import Tarea
from django.utils import timezone
from datetime import datetime

def index(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        descripcion = request.POST.get('descripcion')
        prioridad = request.POST.get('prioridad')
        
        # Capturamos los dos campos por separado
        fecha_dia_str = request.POST.get('fecha_dia')
        fecha_hora_str = request.POST.get('fecha_hora')

        if titulo:
            # Valor por defecto (ahora mismo)
            fecha_final = timezone.now()

            # Si el usuario eligió una fecha (día)
            if fecha_dia_str:
                if fecha_hora_str:
                    # Si puso hora, combinamos: "2025-11-25 14:30"
                    fecha_str_completa = f"{fecha_dia_str} {fecha_hora_str}"
                    try:
                        fecha_final = datetime.strptime(fecha_str_completa, "%Y-%m-%d %H:%M")
                    except ValueError:
                        pass 
                else:
                    # Si NO puso hora, asignamos el final del día (23:59)
                    fecha_str_completa = f"{fecha_dia_str} 23:59"
                    try:
                        fecha_final = datetime.strptime(fecha_str_completa, "%Y-%m-%d %H:%M")
                    except ValueError:
                        pass

            # Guardamos la tarea
            Tarea.objects.create(
                titulo=titulo,
                descripcion=descripcion,
                prioridad=prioridad,
                fecha=fecha_final
            )
        return redirect('index')

    # Ordenamos por fecha
    tareas = Tarea.objects.all().order_by('fecha')
    return render(request, 'tareas/index.html', {'tareas': tareas})

# --- FUNCIONES QUE TE FALTABAN ---

def eliminar_tarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, id=tarea_id)
    tarea.delete()
    return redirect('index')

def completar_tarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, id=tarea_id)
    tarea.completada = True
    tarea.save()
    return redirect('index')