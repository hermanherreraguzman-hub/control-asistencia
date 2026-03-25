import mysql.connector
from mysql.connector import Error, IntegrityError
from typing import Optional, List, Tuple
from datetime import date, time
from config import DB_CONFIG, get_logger
from models import Usuario, Asistencia

logger = get_logger(__name__)

class AsistenciaDAO:
    """Capa de acceso a datos para usuarios y asistencias."""

    def __init__(self):
        self.config = DB_CONFIG

    def _get_connection(self):
        """Crea y retorna una nueva conexión a la base de datos."""
        return mysql.connector.connect(**self.config)

    def obtener_usuario_por_email(self, email: str) -> Optional[Usuario]:
        """Retorna un objeto Usuario si existe y está activo, o None."""
        try:
            with self._get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(
                        "SELECT id, nombre, email, activo FROM usuarios WHERE email = %s AND activo = TRUE",
                        (email,)
                    )
                    row = cursor.fetchone()
                    if row:
                        return Usuario(id=row[0], nombre=row[1], email=row[2], activo=row[3])
                    return None
        except Error as e:
            logger.error(f"Error al obtener usuario: {e}")
            return None

    def existe_asistencia_hoy(self, usuario_id: int) -> bool:
        """Verifica si el usuario ya registró asistencia en el día actual."""
        try:
            with self._get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(
                        "SELECT id FROM asistencias WHERE usuario_id = %s AND fecha = CURDATE()",
                        (usuario_id,)
                    )
                    return cursor.fetchone() is not None
        except Error as e:
            logger.error(f"Error al verificar asistencia: {e}")
            return True  # Por seguridad, asumir que existe para evitar duplicados

    def registrar_asistencia(self, usuario_id: int, fecha: date, hora: time) -> bool:
        """Inserta un registro de asistencia. Retorna True si éxito, False en caso contrario."""
        try:
            with self._get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(
                        "INSERT INTO asistencias (usuario_id, fecha, hora) VALUES (%s, %s, %s)",
                        (usuario_id, fecha, hora)
                    )
                    conn.commit()
                    return True
        except IntegrityError as e:
            logger.warning(f"Violación de unicidad al registrar asistencia: {e}")
            return False
        except Error as e:
            logger.error(f"Error al insertar asistencia: {e}")
            return False

    def reporte_asistencias_usuario(self, usuario_id: int, fecha_inicio: date, fecha_fin: date) -> List[Tuple[date, time]]:
        """Retorna lista de (fecha, hora) para un usuario en un rango."""
        try:
            with self._get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(
                        """
                        SELECT fecha, hora
                        FROM asistencias
                        WHERE usuario_id = %s AND fecha BETWEEN %s AND %s
                        ORDER BY fecha
                        """,
                        (usuario_id, fecha_inicio, fecha_fin)
                    )
                    return cursor.fetchall()
        except Error as e:
            logger.error(f"Error al obtener reporte por usuario: {e}")
            return []

    def reporte_asistencias_fecha(self, fecha: date) -> List[Tuple[str, time]]:
        """Retorna lista de (nombre_usuario, hora) para una fecha."""
        try:
            with self._get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(
                        """
                        SELECT u.nombre, a.hora
                        FROM asistencias a
                        JOIN usuarios u ON a.usuario_id = u.id
                        WHERE a.fecha = %s
                        ORDER BY a.hora
                        """,
                        (fecha,)
                    )
                    return cursor.fetchall()
        except Error as e:
            logger.error(f"Error al obtener reporte por fecha: {e}")
            return []