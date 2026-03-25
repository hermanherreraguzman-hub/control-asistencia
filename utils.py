import re
from datetime import datetime, date

def validar_email(email: str) -> bool:
    """Valida formato básico de email."""
    patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(patron, email) is not None

def validar_fecha(fecha_str: str) -> date:
    """Convierte string a date si tiene formato YYYY-MM-DD, lanza ValueError si no."""
    return datetime.strptime(fecha_str, '%Y-%m-%d').date()