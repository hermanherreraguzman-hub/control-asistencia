from dataclasses import dataclass
from datetime import date, time

@dataclass
class Usuario:
    id: int
    nombre: str
    email: str
    activo: bool

@dataclass
class Asistencia:
    usuario_id: int
    fecha: date
    hora: time