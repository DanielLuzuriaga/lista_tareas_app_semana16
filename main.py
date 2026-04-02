# ==============================
# MAIN - Punto de entrada
# ==============================
# Este archivo inicia el sistema.
# No contiene lógica del negocio.

import tkinter as tk
from servicios.tarea_servicio import TareaServicio
from ui.app_tkinter import AppTkinter


if __name__ == "__main__":

    # Crear ventana principal
    root = tk.Tk()

    # Crear servicio (lógica del sistema)
    servicio = TareaServicio()

    # Crear aplicación gráfica
    app = AppTkinter(root, servicio)

    # Ejecutar ciclo principal
    root.mainloop()