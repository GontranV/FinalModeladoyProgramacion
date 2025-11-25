class Vista:
    """
    Clase paa mostrar mensajes en la consola
    """
    def mostrar_mensaje(self, msg):
        print(msg)

    def mostrar_tareas(self, tareas_diccionario):
        for id, tarea in tareas_diccionario.items():
            print(tareas_diccionario[id])