"""Módulo de pruebas para la aplicación de agenda de tareas.

Este módulo contiene pruebas unitarias para la clase Agenda y sus métodos,
utilizando pytest como framework de testing.
"""

import os
import sys
import json
import pytest

# Configuración crítica de la ruta raíz del proyecto
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

# Ahora importamos después de configurar el path
from modelo.agenda import Agenda


def _write_tasks_file(path, data):
    """Escribe datos en un archivo JSON de tareas.
    
    Args:
        path (str): Ruta del archivo donde se guardarán los datos.
        data (dict): Diccionario con los datos de las tareas a guardar.
    """
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


@pytest.fixture(scope="function", autouse=False)  # Cambié a function scope
def backup_tareas():
    """Fixture de pytest para respaldar y restaurar el archivo de tareas.
    
    Realiza las siguientes operaciones:
    1. Respalda el archivo tareas.json original si existe
    2. Crea un archivo vacío para las pruebas
    3. Después de las pruebas, restaura el archivo original
    
    Yields:
        str: Ruta del archivo de tareas utilizado en las pruebas
    """
    # Obtener la ruta correcta del archivo tareas.json
    ruta = os.path.join(ROOT, "tareas.json")
    archivo_existia = os.path.exists(ruta)
    contenido_original = None
    
    if archivo_existia:
        with open(ruta, "r", encoding="utf-8") as file:
            contenido_original = json.load(file)
    
    # Crear archivo vacío para pruebas
    _write_tasks_file(ruta, {})
    
    yield ruta
    
    # Restaurar el archivo original
    if archivo_existia and contenido_original is not None:
        _write_tasks_file(ruta, contenido_original)
    elif os.path.exists(ruta):
        os.remove(ruta)


def test_add_two_tasks_and_verify_size(backup_tareas):
    """Prueba la adición de dos tareas y verifica el tamaño de la agenda."""
    ruta = backup_tareas
    
    agenda = Agenda()
    agenda.add("Tarea Uno", 1, "2025-09-23", "Descripción uno")
    agenda.add("Tarea Dos", 2, "2025-09-24", "Descripción dos")
    
    assert len(agenda.tareas) == 2, f"Se esperaban 2 tareas, hay {len(agenda.tareas)}"


def test_find_returns_expected_task(backup_tareas):
    """Prueba que el método find devuelve la tarea esperada."""
    ruta = backup_tareas
    tareas = {
        "1": {
            "id": 1,
            "titulo": "Comprar pan",
            "prioridad": 1,
            "fecha": "2025-09-23",
            "descripcion": "Ir a la tienda a comprar pan",
            "estado": False
        },
        "2": {
            "id": 2,
            "titulo": "Llamar a mamá",
            "prioridad": 2,
            "fecha": "2025-09-24",
            "descripcion": "Recordar llamarla",
            "estado": False
        }
    }
    _write_tasks_file(ruta, tareas)
    
    agenda = Agenda()
    resultado = agenda.find("pan")
    
    assert resultado is not None, (
        "find devolvió None pero esperaba una tarea que contenga 'pan'"
    )
    assert resultado["titulo"] == "Comprar pan"


def test_save_and_load_preserve_count_and_title(backup_tareas):
    """Prueba que las operaciones save/load conservan datos correctamente."""
    ruta = backup_tareas
    
    agenda = Agenda()
    agenda.add("Guardar esta tarea", 3, "2025-09-25", "Una tarea para probar save/load")
    
    # Guardar explícitamente
    agenda.save()
    
    # Crear nueva instancia que cargará desde el archivo
    agenda2 = Agenda()
    
    assert len(agenda2.tareas) == 1, (
        f"Se esperaba 1 tarea, hay {len(agenda2.tareas)}"
    )
    
    # Obtener la primera (y única) tarea
    primera_tarea = next(iter(agenda2.tareas.values()))
    assert primera_tarea["titulo"] == "Guardar esta tarea"


def test_done_marks_task_as_completed(backup_tareas):
    """Prueba que el método done marca una tarea como completada."""
    ruta = backup_tareas
    tareas = {
        "1": {
            "id": 1,
            "titulo": "Tarea pendiente",
            "prioridad": 1,
            "fecha": "2025-09-23",
            "descripcion": "Tarea por hacer",
            "estado": False
        }
    }
    _write_tasks_file(ruta, tareas)
    
    agenda = Agenda()
    agenda.done("1")
    
    assert agenda.tareas["1"]["estado"] == True, "La tarea no se marcó como completada"


def test_rm_removes_task(backup_tareas):
    """Prueba que el método rm elimina una tarea."""
    ruta = backup_tareas
    tareas = {
        "1": {
            "id": 1,
            "titulo": "Tarea a eliminar",
            "prioridad": 1,
            "fecha": "2025-09-23",
            "descripcion": "Esta tarea será eliminada",
            "estado": False
        }
    }
    _write_tasks_file(ruta, tareas)
    
    agenda = Agenda()
    initial_count = len(agenda.tareas)
    agenda.rm("1")
    
    assert len(agenda.tareas) == initial_count - 1, "La tarea no fue eliminada"
    assert "1" not in agenda.tareas, "La tarea todavía existe en el diccionario"