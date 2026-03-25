from control import ControlAsistencia
from utils import validar_fecha
from datetime import date

def main():
    control = ControlAsistencia()

    while True:
        print("\n--- SISTEMA DE CONTROL DE ASISTENCIA ---")
        print("1. Registrar asistencia")
        print("2. Reporte por usuario y rango de fechas")
        print("3. Reporte por fecha específica")
        print("4. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            email = input("Ingrese el email del usuario: ").strip()
            control.registrar_asistencia(email)

        elif opcion == "2":
            email = input("Email del usuario: ").strip()
            fecha_ini_str = input("Fecha inicio (YYYY-MM-DD): ").strip()
            fecha_fin_str = input("Fecha fin (YYYY-MM-DD): ").strip()
            try:
                fecha_ini = validar_fecha(fecha_ini_str)
                fecha_fin = validar_fecha(fecha_fin_str)
                control.reporte_por_usuario(email, fecha_ini, fecha_fin)
            except ValueError:
                print("Formato de fecha inválido. Use YYYY-MM-DD.")

        elif opcion == "3":
            fecha_str = input("Fecha (YYYY-MM-DD): ").strip()
            try:
                fecha = validar_fecha(fecha_str)
                control.reporte_por_fecha(fecha)
            except ValueError:
                print("Formato de fecha inválido. Use YYYY-MM-DD.")

        elif opcion == "4":
            print("Saliendo...")
            break

        else:
            print("Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    main()