# ==============================
# MODELO: Tarea
# ==============================
# Esta clase representa la entidad del sistema.
# Aquí solo se manejan datos y comportamiento básico.
# NO contiene nada de interfaz gráfica.

class Tarea:
    def __init__(self, descripcion):
        # Constructor de la clase.
        # Guarda la descripción escrita por el usuario.
        self.descripcion = descripcion

        # Estado de la tarea (False = pendiente, True = completada)
        self.completada = False

    def marcar_completada(self):
        # Cambia el estado de la tarea a completada
        self.completada = True

    def __str__(self):
        # Permite mostrar la tarea como texto en el Listbox
        estado = "✔" if self.completada else "✘"
        return f"{estado} {self.descripcion}"