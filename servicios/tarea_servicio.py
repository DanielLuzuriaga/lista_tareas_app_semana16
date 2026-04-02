# ==============================
# SERVICIO: Lógica del negocio
# ==============================
# Aquí se maneja toda la lógica del sistema.
# NO se usa Tkinter en esta capa.

from modelos.tarea import Tarea


class TareaServicio:

    def __init__(self):
        # Lista que almacenará las tareas
        self.tareas = []

    def agregar_tarea(self, descripcion):
        # Agrega una nueva tarea si el texto no está vacío
        if descripcion.strip() != "":
            nueva_tarea = Tarea(descripcion)
            self.tareas.append(nueva_tarea)

    def obtener_tareas(self):
        # Devuelve la lista completa de tareas
        return self.tareas

    def marcar_completada(self, indice):
        # Marca una tarea como completada según su posición
        if 0 <= indice < len(self.tareas):
            self.tareas[indice].marcar_completada()

    def eliminar_tarea(self, indice):
        # Elimina una tarea según su posición
        if 0 <= indice < len(self.tareas):
            self.tareas.pop(indice)