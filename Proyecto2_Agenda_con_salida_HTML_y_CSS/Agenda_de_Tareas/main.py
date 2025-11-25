from controlador.controlador import Controlador
from vista.export_html import Export_html

def main():
	"""
	Aquí solo se llama al Controlador con el método para
	gestionar los comandos que se pasen en la ejecución
	"""
	ctrl = Controlador()
	ctrl.gestion_args()

	#genera_html = Export_html()
	#genera_html.genera_Index()

main()