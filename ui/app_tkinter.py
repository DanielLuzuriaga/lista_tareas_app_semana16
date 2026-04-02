# ==============================
# INTERFAZ GRÁFICA (Tkinter)
# ==============================
# Esta clase maneja únicamente la interfaz.
# Se comunica con la capa de servicios,
# pero no contiene lógica de negocio.

import tkinter as tk
from tkinter import messagebox


class AppTkinter:

    def __init__(self, root, servicio):
        # root: ventana principal
        # servicio: objeto que contiene la lógica

        self.root = root
        self.servicio = servicio

        # Configuración básica de la ventana
        self.root.title("Manejadores de eventos")
        self.root.geometry("400x400")

        # Crear componentes visuales
        self.crear_componentes()

        # Configurar atajos de teclado
        self.configurar_eventos_teclado()

    def crear_componentes(self):

        # ==============================
        # Información institucional
        # ==============================

        # Label Universidad
        self.label_universidad = tk.Label(
            self.root,
            text="Universidad Estatal Amazónica",
            font=("Arial", 10, "bold")
        )
        self.label_universidad.pack()

        # Label Autor
        self.label_autor = tk.Label(
            self.root,
            text="Autor: Daniel Luzuriaga",
            font=("Arial", 9)
        )
        self.label_autor.pack(pady=(0, 10))

        # ==============================
        # Campo de entrada de texto
        # ==============================

        self.entry = tk.Entry(self.root, width=30)
        self.entry.pack(pady=10)

        # ==============================
        # Botón Agregar
        # ==============================

        self.boton_agregar = tk.Button(
            self.root,
            text="Agregar Tarea",
            command=self.agregar_tarea  # Evento clic
        )
        self.boton_agregar.pack()

        # ==============================
        # Lista de tareas
        # ==============================

        self.lista = tk.Listbox(self.root, width=50)
        self.lista.pack(pady=10)

        # ==============================
        # Botón Completar
        # ==============================

        self.boton_completar = tk.Button(
            self.root,
            text="Marcar como Completada",
            command=self.marcar_tarea
        )
        self.boton_completar.pack()

        # ==============================
        # Botón Eliminar
        # ==============================

        self.boton_eliminar = tk.Button(
            self.root,
            text="Eliminar Tarea",
            command=self.eliminar_tarea
        )
        self.boton_eliminar.pack()

    # ==========================================
    # MÉTODOS ASOCIADOS A BOTONES
    # ==========================================

    def agregar_tarea(self):
        # Obtiene el texto del campo
        descripcion = self.entry.get()

        # Llama al servicio para agregar la tarea
        self.servicio.agregar_tarea(descripcion)

        # Limpia el campo de texto
        self.entry.delete(0, tk.END)

        # Actualiza la lista visual
        self.actualizar_lista()

    def marcar_tarea(self):
        # Obtiene la selección actual del Listbox
        seleccion = self.lista.curselection()

        if seleccion:
            indice = seleccion[0]

            # Llama al servicio
            self.servicio.marcar_completada(indice)

            # Actualiza la vista
            self.actualizar_lista()
        else:
            messagebox.showwarning("Aviso", "Selecciona una tarea")

    def eliminar_tarea(self):
        # Obtiene la selección actual
        seleccion = self.lista.curselection()

        if seleccion:
            indice = seleccion[0]

            # Llama al servicio
            self.servicio.eliminar_tarea(indice)

            # Actualiza la vista
            self.actualizar_lista()
        else:
            messagebox.showwarning("Aviso", "Selecciona una tarea")

    # ==========================================
    # EVENTOS DE TECLADO (.bind)
    # ==========================================

    def configurar_eventos_teclado(self):

        # Enter → Agregar tarea
        self.root.bind("<Return>", lambda event: self.agregar_tarea())

        # Tecla C → Marcar como completada
        self.root.bind("<c>", lambda event: self.marcar_tarea())

        # Delete → Eliminar tarea
        self.root.bind("<Delete>", lambda event: self.eliminar_tarea())

        # Escape → Cerrar aplicación
        self.root.bind("<Escape>", lambda event: self.root.quit())

    # ==========================================
    # ACTUALIZAR LISTA VISUAL
    # ==========================================

    def actualizar_lista(self):

        # Borra todo el contenido actual del Listbox
        self.lista.delete(0, tk.END)

        # Inserta nuevamente todas las tareas
        for tarea in self.servicio.obtener_tareas():
            self.lista.insert(tk.END, str(tarea))