import pyodbc
import json

class GestorEstudiantes:

    def __init__(self):
        """Carga el archivo config.json y establece la conexión a SQL Server"""
        try:
            with open("config.json", "r", encoding="utf-8") as archivo:
                config = json.load(archivo)

            servidor = config["name_server"]
            base_datos = config["database"]
            usuario = config["user"]
            password = config["password"]
            driver = config["driver"]

            self.connection_string = (
                f"DRIVER={driver};"
                f"SERVER={servidor};"
                f"DATABASE={base_datos};"
                f"UID={usuario};"
                f"PWD={password};"
                "TrustServerCertificate=yes;"
            )

            self.conexion = pyodbc.connect(self.connection_string)
            print("✔ Conexión establecida correctamente.")

        except Exception as e:
            print("❌ Error al conectar a SQL Server:", e)

    # -------------------------------------------------------------
    # CREAR
    # -------------------------------------------------------------
    def crear_estudiante(self):
        try:
            nombres = input("Ingrese nombre: ")
            apellidos = input("Ingrese apellido: ")

            cursor = self.conexion.cursor()
            cursor.execute(
                "EXEC sp_crear_estudiante ?, ?",
                (nombres, apellidos)
            )
            self.conexion.commit()
            print("✔ Estudiante creado correctamente.")

        except Exception as e:
            print("❌ Error al crear estudiante:", e)

    # -------------------------------------------------------------
    # CONSULTAR
    # -------------------------------------------------------------
    def consultar_estudiantes(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("EXEC sp_consultar_estudiantes")
            registros = cursor.fetchall()

            print("\n📋 LISTA DE ESTUDIANTES")
            print("-" * 40)
            for fila in registros:
                print(
                    f"ID: {fila.IDEstudiante} | "
                    f"Nombre: {fila.NombreEstudiante} | "
                    f"Apellido: {fila.ApellidoEstudiante}"
                )

        except Exception as e:
            print("❌ Error al consultar estudiantes:", e)

    # -------------------------------------------------------------
    # ACTUALIZAR
    # -------------------------------------------------------------
    def actualizar_estudiante(self):
        try:
            id_est = int(input("Ingrese ID del estudiante a actualizar: "))
            nuevo_nombre = input("Nuevo nombre: ")
            nuevo_apellido = input("Nuevo apellido: ")

            cursor = self.conexion.cursor()
            cursor.execute(
                "EXEC sp_actualizar_estudiante ?, ?, ?",
                (id_est, nuevo_nombre, nuevo_apellido)
            )
            self.conexion.commit()
            print("✔ Estudiante actualizado.")

        except Exception as e:
            print("❌ Error al actualizar estudiante:", e)

    # -------------------------------------------------------------
    # ELIMINAR
    # -------------------------------------------------------------
    def eliminar_estudiante(self):
        try:
            id_est = int(input("Ingrese ID del estudiante a eliminar: "))

            cursor = self.conexion.cursor()
            cursor.execute(
                "EXEC sp_eliminar_estudiante ?",
                (id_est,)
            )
            self.conexion.commit()
            print("✔ Estudiante eliminado.")

        except Exception as e:
            print("❌ Error al eliminar estudiante:", e)

    # -------------------------------------------------------------
    # MENÚ
    # -------------------------------------------------------------
    def ejecutar_menu(self):
        while True:
            print("\n=== SISTEMA CRUD ESTUDIANTES ===")
            print("1. Crear estudiante")
            print("2. Consultar estudiantes")
            print("3. Actualizar estudiante")
            print("4. Eliminar estudiante")
            print("5. Salir")

            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                self.crear_estudiante()
            elif opcion == "2":
                self.consultar_estudiantes()
            elif opcion == "3":
                self.actualizar_estudiante()
            elif opcion == "4":
                self.eliminar_estudiante()
            elif opcion == "5":
                print("Saliendo del sistema...")
                break
            else:
                print("❌ Opción no válida. Intente nuevamente.")
