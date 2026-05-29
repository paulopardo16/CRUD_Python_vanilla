"""
services.py
------------
Capa de lógica de negocio. Maneja las operaciones CRUD a nivel de aplicación.
"""

from models.entities import Estudiante
from data.repository import EstudianteRepository

class EstudianteService:
    """
    Proporciona los métodos de negocio para gestionar estudiantes.
    """

    def agregar_estudiante(self, nombre: str, edad: int, grado: float):
        estudiante = Estudiante(nombre, edad, grado)
        EstudianteRepository.insertar(estudiante)

    def listar_estudiantes(self):
        return EstudianteRepository.obtener_todos()

    def actualizar_estudiante(self, nombre_original: str, nombre: str, edad: int, grado: float):
        estudiante = Estudiante(nombre, edad, grado)
        EstudianteRepository.actualizar(nombre_original, estudiante)

    def eliminar_estudiante(self, nombre: str):
        EstudianteRepository.eliminar(nombre)
