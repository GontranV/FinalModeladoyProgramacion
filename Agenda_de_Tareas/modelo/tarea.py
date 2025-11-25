class Tarea:
    def __init__(self, id, titulo, prioridad, fecha, descripcion, estado):
        """
        Método Constructor de las Tareas, diccionarios para
        guardar los datos de cada tarea

        Argumentos:
            id (int): Este lo genera la agenda para que cada tarea un id unico
            titulo (string)
            prioridad (int): del 1 al 5
            fecha (string): formato XXXX-XX-XX
            descripcion (string): string
            estado (booleano): si la tarea esta comletada o no
        """
        self.tarea = {       
            'id': id,
            'titulo': titulo,
            'prioridad': prioridad,
            'fecha': fecha,
            'descripcion': descripcion,
            'estado': estado
            }