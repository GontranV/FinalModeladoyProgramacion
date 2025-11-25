from .tarea import Tarea
import json
import os

class Agenda:
    """
    CLase general que gestiona las operaciones que se hacen con
    las tareas, las gestiona en un diccionario, con su ID
    , y las tareas a  su vez se crean como un diccionario
    """
    def __init__(self):
        """
        Método Constructor de la Agenda, trata de buscar el archivo tareas.json
        para tener persistencia con los datos de las ejecuciones pasadas, si no 
        lo encuentra lo creo, retoma o inicia tanto el diccionario de tareas y 
        el contador
        """
        directorio_actual = os.path.dirname(__file__)
        ruta_archivo = os.path.join(directorio_actual, '..', 'tareas.json')
        
        self.tareas = {}
        
        if os.path.exists(ruta_archivo):
            with open(ruta_archivo, mode="r", encoding="utf-8") as read_file:
                datos = json.load(read_file)
                if isinstance(datos, list):
                    self.tareas = {str(i+1): tarea for i, tarea in enumerate(datos)}
                else:
                    self.tareas = datos
        else:
            self.tareas = {}

        if self.tareas:
            claves_enteros = [int(key) for key in self.tareas.keys() if key.isdigit()]
            if claves_enteros:
                self.contador_id = max(claves_enteros) 
            else:
                self.contador_id = 1
        else:
            self.contador_id = 1


    def add(self, titulo, prioridad, fecha, descripcion, estado=False):
        """
        Método que agrega dado ciertos parámetros una tarea
        luego agrega la tarea al diccionario de tareas y guarda 
        los cambio en el archivo
        """
        self.contador_id += 1
        id_nueva_tarea = self.contador_id
        nueva_tarea = Tarea(id_nueva_tarea, titulo, prioridad, fecha, descripcion, estado)
        self.tareas[id_nueva_tarea] = nueva_tarea.tarea
        print("Tarea Agregada")
        self.save()

    def find(self, texto):
        """
        Método que busca un string en el nombre y descripcion
        de cada tarea y regresa la 1er tarea en que lo encuentre
        """
        print("Probando la función find")
        for id in self.tareas:
            if texto in self.tareas[id]["titulo"] or texto in self.tareas[id]["descripcion"]:
                return self.tareas[id] 
        
        print("El subtexto " + texto + " no se encuentra en las tareas o su descripcion")

    def done(self, id):
        """
        Método para que dado el ID
        marque la tarea como completada
        o en su caso manda mensaje error
        """
        if id in self.tareas:
            self.tareas[id]["estado"] = True
            print(f"Tarea con ID {id} marcada como completada.")
            self.save()
        else:
            print(f"El ID {id} no corresponde a ninguna tarea")

    def save(self):
        """
        método para guardar los cambios que se han hecho
        en el archivo tareas.json
        """
        with open("tareas.json", mode="w", encoding="utf-8") as write_file:
            json.dump(self.tareas, write_file, indent=2)

    def rm(self, id):
        """
        método para eliminar una tarea de la estrucutra
        """
        if id in self.tareas:
            print("Se eliminó la tarea con ID: "  +id)
            print(self.tareas[id])
            self.tareas.pop(id)
        else:
            print("No hay Tarea con el ID dado")
            
        self.save()

    def ls(self, tipo_de_orden=""):
        """
        Método para reordenar el diccionario de las tareas según el parametro que
        se especifica (fecha / prioridad / titulo)
        """

        def clave_ordenacion(item, campo):
            """
            Método para manejar valores None en los campos del diccionario
            """
            valor = item[1][campo]
            
            if valor is None:
                if campo == 'prioridad':
                    return float('5')  
                elif campo == 'fecha':
                    return '9999-12-31'  
                else: 
                    return 'zzzz'  
            return valor

        if tipo_de_orden == "fecha":
            self.tareas = dict(sorted(self.tareas.items(), 
                                     key=lambda tarea: clave_ordenacion(tarea, 'fecha')))

        elif tipo_de_orden == "prioridad":
            self.tareas = dict(sorted(self.tareas.items(), 
                                     key=lambda tarea: clave_ordenacion(tarea, 'prioridad')))

        elif tipo_de_orden == "titulo":
            self.tareas = dict(sorted(self.tareas.items(), 
                                    key=lambda tarea: clave_ordenacion(tarea, 'titulo')))

        else:
            print("El parámetro para ordenar que especificaste NO corresponde a uno válido (fecha|prioridad|titulo)")
            print("Se ordenará por prioridad")
            self.tareas = dict(sorted(self.tareas.items(), key=lambda tarea: tarea[1]['prioridad']))

        self.save()





