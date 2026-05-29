"""
main.py
--------
Punto de entrada principal del sistema CRUD de Estudiantes.
"""

import os
import sys
import tkinter as tk
import data.database

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

try:
    from ui.app import EstudianteApp
except ImportError as e:
    print(f"[ERROR] No se pudo importar la interfaz: {e}")
    sys.exit(1)


def main():
    root = tk.Tk()
    app = EstudianteApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
