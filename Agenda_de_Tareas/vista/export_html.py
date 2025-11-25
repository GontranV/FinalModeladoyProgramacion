from modelo.tarea import Tarea
from modelo.agenda import Agenda
import os

class Export_html:

	def __init__(self):
		self.agenda = Agenda()


	
	def genera_Index(self):	
		
		tareas = self.agenda.tareas
		html_inicio = """
		<!DOCTYPE html>
		<html lang="es">
		<head>
  		 <meta charset="utf-8">
  		 <title>WORK-IT</title>
		 <link rel="stylesheet" href="estilos.css">
		</head>
		<body>
		
		"""
		html_final = """
		</body>
		</html>
		"""

		with open("index.html", mode="w", encoding="utf-8") as escritor:
			escritor.write(html_inicio)
			escritor.write(" <h1>WORK-IT</h1>")
			for tarea in tareas.values():
				string_tarea_html = self.renglon_tarea(tarea)
				escritor.write(string_tarea_html)
			escritor.write(html_final)

		
	def renglon_tarea(self, tarea):
    	
		clase = "completada" if tarea['estado'] else "pendiente"
		tarea = f"""
				<div id = "contenedor-tarea">
		    	<div  class="tarea recuadro {clase}">
			        <h2>{tarea['titulo']}</h2>
					<hr>
			        <p><strong>Prioridad:</strong> {tarea['prioridad']}</p>
			        <p><strong>Fecha:</strong> {tarea['fecha']}</p>
			        <p><strong>Descripción:</strong> {tarea['descripcion'] or 'Sin descripción'}</p>
			        <p><strong>Estado:</strong> {"Completada" if tarea['estado'] else "Pendiente"}</p>
			    </div>
    			"""
		return tarea

