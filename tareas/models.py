from django.db import models
from django.utils import timezone  # <--- IMPORTANTE: Agrega esto arriba

class Tarea(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True, null=True)
    prioridad = models.IntegerField(default=1)
    completada = models.BooleanField(default=False)
    
    # CAMBIO AQUÍ: Quitamos auto_now_add y ponemos default=timezone.now
    fecha = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.titulo