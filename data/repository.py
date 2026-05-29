"""
repository.py
--------------
Capa de acceso a datos. Define funciones para interactuar con la base de datos SQLite.
"""

import sqlite3
from models.entities import Estudiante

DATABASE_NAME = "database.db"

class EstudianteRepository:

    @staticmethod
    def insertar(estudiante: Estudiante):
        with sqlite3.connect(DATABASE_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO estudiante (nombre, edad, grado) VALUES (?, ?, ?)",
                estudiante.to_tuple()
            )
            conn.commit()

    @staticmethod
    def obtener_todos():
        with sqlite3.connect(DATABASE_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT nombre, edad, grado FROM estudiante")
            filas = cursor.fetchall()
            return [Estudiante(*fila) for fila in filas]

    @staticmethod
    def actualizar(nombre_original, estudiante: Estudiante):
        with sqlite3.connect(DATABASE_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE estudiante
                SET nombre = ?, edad = ?, grado = ?
                WHERE nombre = ?
            """, (estudiante.nombre, estudiante.edad, estudiante.grado, nombre_original))
            conn.commit()

    @staticmethod
    def eliminar(nombre):
        with sqlite3.connect(DATABASE_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM estudiante WHERE nombre = ?", (nombre,))
            conn.commit()
