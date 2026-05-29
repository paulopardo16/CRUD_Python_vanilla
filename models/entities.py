"""
entities.py
------------
Define las clases modelo del proyecto (Entidades).
"""

class Estudiante:
    """
    Representa un estudiante en el sistema CRUD.
    """

    def __init__(self, nombre: str, edad: int, grado: float):
        self.nombre = nombre
        self.edad = edad
        self.grado = grado

    def to_tuple(self) -> tuple:
        """
        Retorna una tupla con los datos del estudiante (útil para operaciones SQL).
        """
        return (self.nombre, self.edad, self.grado)

    def __str__(self):
        return f"{self.nombre} - {self.edad} años - Grado {self.grado}"
