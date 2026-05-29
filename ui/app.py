"""
app.py
------
Interfaz gráfica (UI) del sistema CRUD de Estudiantes usando Tkinter.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from logic.services import EstudianteService

class EstudianteApp:
    """
    Interfaz principal de la aplicación CRUD con Tkinter.
    """

    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Estudiantes - CRUD Vanilla")
        self.root.geometry("600x400")
        self.root.resizable(False, False)

        self.service = EstudianteService()

        # Widgets
        self.nombre_var = tk.StringVar()
        self.edad_var = tk.StringVar()
        self.grado_var = tk.StringVar()

        self.crear_widgets()
        self.refrescar_tabla()

    def crear_widgets(self):
        """
        Crea y organiza los widgets de la interfaz.
        """
        tk.Label(self.root, text="Nombre:").grid(row=0, column=0, padx=10, pady=5)
        tk.Entry(self.root, textvariable=self.nombre_var).grid(row=0, column=1, pady=5)

        tk.Label(self.root, text="Edad:").grid(row=1, column=0, padx=10, pady=5)
        tk.Entry(self.root, textvariable=self.edad_var).grid(row=1, column=1, pady=5)

        tk.Label(self.root, text="Grado:").grid(row=2, column=0, padx=10, pady=5)
        tk.Entry(self.root, textvariable=self.grado_var).grid(row=2, column=1, pady=5)

        tk.Button(self.root, text="Agregar", command=self.agregar).grid(row=3, column=0, pady=10)
        tk.Button(self.root, text="Actualizar", command=self.actualizar).grid(row=3, column=1, pady=10)
        tk.Button(self.root, text="Eliminar", command=self.eliminar).grid(row=3, column=2, pady=10)

        self.tree = ttk.Treeview(self.root, columns=("nombre", "edad", "grado"), show="headings")
        self.tree.heading("nombre", text="Nombre")
        self.tree.heading("edad", text="Edad")
        self.tree.heading("grado", text="Grado")
        self.tree.grid(row=4, column=0, columnspan=3, pady=10)
        self.tree.bind("<ButtonRelease-1>", self.seleccionar_fila)

    def refrescar_tabla(self):
        """
        Carga los registros actuales en la tabla.
        """
        for row in self.tree.get_children():
            self.tree.delete(row)

        for estudiante in self.service.listar_estudiantes():
            self.tree.insert("", "end", values=(estudiante.nombre, estudiante.edad, estudiante.grado))

    def agregar(self):
        """
        Agrega un nuevo estudiante.
        """
        try:
            self.service.agregar_estudiante(
                self.nombre_var.get(),
                int(self.edad_var.get()),
                float(self.grado_var.get())
            )
            messagebox.showinfo("Éxito", "Estudiante agregado correctamente.")
            self.refrescar_tabla()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo agregar: {e}")

    def actualizar(self):
        """
        Actualiza el estudiante seleccionado.
        """
        seleccionado = self.tree.focus()
        if not seleccionado:
            messagebox.showwarning("Atención", "Seleccione un estudiante para actualizar.")
            return

        nombre_original = self.tree.item(seleccionado)["values"][0]

        try:
            self.service.actualizar_estudiante(
                nombre_original,
                self.nombre_var.get(),
                int(self.edad_var.get()),
                float(self.grado_var.get())
            )
            messagebox.showinfo("Éxito", "Estudiante actualizado correctamente.")
            self.refrescar_tabla()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo actualizar: {e}")

    def eliminar(self):
        """
        Elimina el estudiante seleccionado.
        """
        seleccionado = self.tree.focus()
        if not seleccionado:
            messagebox.showwarning("Atención", "Seleccione un estudiante para eliminar.")
            return

        nombre = self.tree.item(seleccionado)["values"][0]

        if messagebox.askyesno("Confirmar", f"¿Eliminar a {nombre}?"):
            try:
                self.service.eliminar_estudiante(nombre)
                self.refrescar_tabla()
                messagebox.showinfo("Éxito", "Estudiante eliminado.")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo eliminar: {e}")

    def seleccionar_fila(self, event):
        """
        Carga los datos del estudiante seleccionado en los campos de entrada.
        """
        seleccionado = self.tree.focus()
        if seleccionado:
            valores = self.tree.item(seleccionado)["values"]
            self.nombre_var.set(valores[0])
            self.edad_var.set(valores[1])
            self.grado_var.set(valores[2])
