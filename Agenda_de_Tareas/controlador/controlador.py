from modelo.tarea import Tarea
from modelo.agenda import Agenda
from vista.vista import Vista
from vista.export_html import Export_html

import argparse
import sys
import json

class Controlador:
    """Clase que controla la interacción entre la vista y la agenda de tareas."""
    def __init__(self):  
        """Inicia el controlador con una agenda y una vista."""
        self.agenda = Agenda()
        self.vista = Vista()
        self.genera_html = Export_html()


    def mostrar_agenda(self):
        """Muestra todas las tareas almacenadas en la agenda."""
        self.vista.mostrar_tareas(self.agenda.tareas)

    def gestion_args(self):  
        """"
        Gestiona los argumentos de comandos para ejecutar diferentes comandos.

        Los comandos son:
        - add: Agrega una nueva tarea.
        - ls: Lista todas las tareas.
        - find: Busca tareas por texto.
        - done: Marca una tarea como completada.
        - rm: Elimina una tarea de nuestras tareas
        """
        parser = argparse.ArgumentParser(description="Organizador de tareas.")
        subparsers = parser.add_subparsers(dest='comando', help='Comandos disponibles')

        """Comando add"""
        parser_add = subparsers.add_parser('add', help='Agregar una nueva tarea.')
        parser_add.add_argument('--nombre', type=str, required=True, help='Nombre de la tarea')
        parser_add.add_argument('--fecha', type=str, help='Fecha de creación de la tarea')
        parser_add.add_argument('--prioridad', type=int, choices=range(1,6), default=1, help='Nivel de prioridad (1-5)')
        parser_add.add_argument('--descripcion', type=str, help='Descripción de la tarea')
        parser_add.add_argument('--estado', action='store_true', help='Marca la tarea como completada')

        """Comando ls"""
        parser_ls = subparsers.add_parser('ls', help='Muestra todas las tareas, segun el orden requerido')
        parser_ls.add_argument('tipo_de_orden', type=str, help='Parámetro de como se ordenara')

        """Comando find"""
        parser_find = subparsers.add_parser('find', help='Busca tareas por texto')
        parser_find.add_argument('texto', type=str, help='Texto a buscar en título o descripción')

        """Comando done"""
        parser_done = subparsers.add_parser('done', help='Marca una tarea como completada')
        parser_done.add_argument('id', type=str, help='ID de la tarea a marcar como completada')

        """Comando rm"""
        parser_rm = subparsers.add_parser('rm', help='Borra una tarea de la Agenda por su ID')
        parser_rm.add_argument('id', type=str, help='ID de la tarea a borrar')

        """Comando web"""
        parser_web = subparsers.add_parser('web', help='Genera la agenda con HTML y CSS')

        args = parser.parse_args()

        if args.comando == 'add':
            self.agenda.add(
                titulo=args.nombre,
                prioridad=args.prioridad,
                fecha=args.fecha,
                descripcion=args.descripcion,
                estado=args.estado
            )
            print(f"Tarea '{args.nombre}' agregada con prioridad: {args.prioridad}")
        elif args.comando == 'ls':
            self.agenda.ls(args.tipo_de_orden)
            self.mostrar_agenda()
        elif args.comando == 'find':
            resultado = self.agenda.find(args.texto)
            print(resultado)
        elif args.comando == 'done':  
            self.agenda.done(args.id)
        elif args.comando == "rm":
            self.agenda.rm(args.id)
        elif args.comando == "web":
            self.genera_html.genera_Index()
            print("Se geneŕo el archivo index.html con la salida en la web")
        else:
            parser.print_help()