# Proyecto3_Final
 Entrega de Proyecto Final

Integrantes: 
Treviño Puebla Héctor Jerome
Gontran Eliut Villalobos Juárez

INSTRUCCIONES DE EJECUCIÓN:

Desde la Carpeta principal (la que contiene manage.py), primero activaremos el entorno virtual:

Primero creamos el entorno:
	```
	python3 -m venv venv
	```

Activamos el entorno virtual con:
	```
	source venv/bin/activate
	```

Instalamos Django (que fue el framework que elegimos):
	```
	pip install django
	```

Ahora para utilizar la agenda inicializamos el servidor con el comando:
	```
	python manage.py runserver
	```

Una vez hecho esto abrimos la IP señalada en algun navegador.


USO DE LA AGENDA:

En esta última entrega aún conservmos el "diseño" que habíamos hecho en el Proyecto 2, poniendo las tareas como si fueran post-its en un cuaderno, hasta arriba está el formulario para crear las nuevas tareas. Este tiene los cambos de título (obligatorio), detalles o notas (este es opcional, es decir que la tarea se creará aun sin estos), fecha (obligatorio), esta se puede agregar tecleandola o con un pequeño calendario desplegable, la hora también se pueda agregar pero esta es opcional. Por último la prioridad esta en un valor preestablecido de 1 pero se puede cambiar (1 - 5).
 
Una vez llenado el formulario (al menos con las opciones obligatorias), se da clic en "Agregar Tarea", lo que guarda la tarea y la muestra abajo de este formulario, al principio en rojo hasta que se presione "Marcar como Lista" lo que la cambiará a verde. Las tareas se pueden eliminar (ya sea que estén completadas o no). 

También hay una barra abajo del formulario para hacer búsquedas por título o por la descripción, esta mostrará la tarea con las palabras especificadas o mandará un mesnaje de que no la hay. Para volver a ver todas las tareas hay que presionar limpiar.


POSIBLES MEJORAS:

El proyecto puede mejorar en muchos campos para empezar en el diseño, también por ejemplo las cosas que superaban la funcionalidad mínima, es decir, poder editar los campos de la tarea una vez creada, agregar tags a las tareas para poder diferenciarlas de escuela, trabajo, pendientes del hogar, etc. 

Pensandoló en otras funciones podría tener un sistemas de notificaciones que se base en la fecha y prioridad de la tarea para avisar al usuario. Hacer un sistema de logros y eficiencia por las tareas que vas completando, en donde talvez tienes una racha si eres más productivo. Si se pudiera escalar a algo como tipo red social se podrían tener tareas o proyectos en equipo en donde más de una persona es responsable de una tarea, entre otras muchas cosas. 


IMÁGENES DE LA AGENDA EN USO:

Agregamos una tarea (con descripción):
![Resultado Final1]( imagen1.png "Imagen 1")

Agregamos otra tarea (sin descripción):
![Resultado Final2]( imagen2.png "Imagen 2")

Marcamos como completada una tarea:
![Resultado Final3]( imagen3.png "Imagen 3")

Eliminamos una tarea:
![Resultado Final4]( imagen4.png "Imagen 4")

(Dejamos las tareas como en el ejemplo mostrado en las imágenes pero se pueden agregar distintos)
(La persistencia de datos se hace con SQLite (se guarda en db.sqlite3)).