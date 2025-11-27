# Proyecto2_Agenda_con_salida_en_HTML_y_CSS
 Entrega de Proyecto 2

Integrantes: 
Treviño Puebla Héctor Jerome \n
Gontran Eliut Villalobos Juárez

Ejecutar desde la carpeta Agenda_de_tareas
	```
	cd Agenda_de_Tareas/
	```
Ejecución (desde la carpeta Agenda_de_tareas):
	```
	python3 main.py <comando> <banderas>
	```
Para hacer la ejecución después de:
	```
	python3 main.py
	```
se agrega el comando de la instrucción y en su caso los valores que se requieran

En esta versión los comandos posibles son: add, find, ls, done, web

En particular para este segundo proyecto, la bandera que se implemento es la web, esta bandera llama a export_html.py para genera el archivo index.html que genera la pagina web con HTML y  CSS.

Ejecución para la web:
	```
	python3 main.py web
	```
Para abrir el index.html usar comando del navegador (por ejemplo en firefox):
	```
	firefox index.html
	```
Se siguen soportando las banderas del proyecto 1, desde la terminal, para agregar tareas, marcar completadas (add, find, ls, done,).

Como en los siguientes ejemplos:

Agrega una tarea con los atributos marcados con las banderas --:
	```	
	python3 main.py add --nombre "Hacer Proyecto Modelado" --fecha 2025-09-07 --prioridad 1 --descripcion "Hacer el 1er avance de la Agenda de Tareas"
	```
Busca una cadena en el titulo o descripcion con el método find:
	```
	python3 main.py find "Modelado"
	```
Lista las tareas dado una clase de orden (fecha / prioridad / titulo):
	```
	python3 main.py ls prioridad
	```
Marca una tarea completada por su ID:
	```
	python3 main.py done 2
	```
Quitar una tarea:
	```
	python3 main.py rm 2
	```

Dentro de la carpeta en la que se ejecuta (Agenda_de_tareas) ya hay un archivo "tareas.json" guardado con alguna tareas en el como demo.
Se pueden seguir guardando o haciendo operaciones en este archivo o si se borra al volver ejecutarlo se creará uno nuevo.

Para las pruebas, estás las implementamos con pytest, usar el comando:
	pytest

desde la carpeta donde se ejecuta el main.py

![Resultado Final]( final.png "Imagen Final")