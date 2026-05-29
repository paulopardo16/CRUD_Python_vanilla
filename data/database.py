"""
database.py
------------
Configuración y creación de la base de datos SQLite para el proyecto CRUD.
"""

import sqlite3

# ============================================================
# 📦 Creación de la base de datos y tabla
# ============================================================

def crear_tablas():
    """
    Crea la base de datos y las tablas si no existen.
    """
    conexion_db = sqlite3.connect('database.db')
    c = conexion_db.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS estudiante (
            nombre TEXT,
            edad INTEGER,
            grado REAL
        )
    """)

    conexion_db.commit()
    conexion_db.close()


# Crear las tablas automáticamente al importar el módulo
crear_tablas()
