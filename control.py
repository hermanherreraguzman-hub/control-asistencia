from datetime import date, time, datetime
from typing import Optional
from dao import AsistenciaDAO
from utils import validar_email
from config import get_logger

logger = get_logger(__name__)

class ControlAsistencia:
    """Lógica de negocio del sistema de control de asistencia."""

    def __init__(self):
        self.dao = AsistenciaDAO()

    def registrar_asistencia(self, email: str) -> bool:
        """
        Registra asistencia para el email dado si el usuario existe y no registró hoy.
        Retorna True si éxito, False en caso contrario.
        """
        if not validar_email(email):
            logger.error(f"Email inválido: {email}")
            return False

        usuario = self.dao.obtener_usuario_por_email(email)
        if not usuario:
            logger.warning(f"Intento de registro con email inexistente o inactivo: {email}")
            return False

        if self.dao.existe_asistencia_hoy(usuario.id):
            logger.info(f"Usuario {usuario.nombre} ya registró asistencia hoy.")
            return False

        fecha_hoy = date.today()
        hora_actual = datetime.now().time()

        if self.dao.registrar_asistencia(usuario.id, fecha_hoy, hora_actual):
            logger.info(f"Asistencia registrada: {usuario.nombre} - {fecha_hoy} {hora_actual}")
            return True
        else:
            logger.error(f"Error al guardar asistencia para {usuario.nombre}")
            return False

    def reporte_por_usuario(self, email: str, fecha_inicio: date, fecha_fin: date) -> None:
        """Muestra reporte de asistencias para un usuario en un rango de fechas."""
        if fecha_inicio > fecha_fin:
            logger.error("La fecha inicio no puede ser mayor que la fecha fin.")
            return

        usuario = self.dao.obtener_usuario_por_email(email)
        if not usuario:
            logger.warning(f"Usuario no encontrado: {email}")
            return

        registros = self.dao.reporte_asistencias_usuario(usuario.id, fecha_inicio, fecha_fin)

        print(f"\n--- Reporte de asistencias para {usuario.nombre} ---")
        print(f"Período: {fecha_inicio} a {fecha_fin}")
        if not registros:
            print("No se encontraron registros.")
        else:
            for fecha, hora in registros:
                print(f"{fecha} - {hora}")
        print("----------------------------------------\n")

    def reporte_por_fecha(self, fecha: date) -> None:
        """Muestra reporte de asistencias de todos los usuarios en una fecha."""
        registros = self.dao.reporte_asistencias_fecha(fecha)

        print(f"\n--- Reporte de asistencias para la fecha {fecha} ---")
        if not registros:
            print("No se encontraron registros.")
        else:
            for nombre, hora in registros:
                print(f"{nombre} - {hora}")
        print("----------------------------------------\n")