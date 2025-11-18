import json
import pyodbc

# Cargar config.json
with open("config.json", "r") as file:
    config = json.load(file)

# Construir connection string
connection_string = (
    f"DRIVER={config['driver']};"
    f"SERVER={config['name_server']};"
    f"DATABASE={config['database']};"
    f"UID={config['user']};"
    f"PWD={config['password']};"
    "TrustServerCertificate=yes;"  # ← importante para evitar error SSL
)

# Intentar conectar
try:
    conn = pyodbc.connect(connection_string)
    print("✅ Conexión exitosa a SQL Server")
    conn.close()
except Exception as e:
    print("❌ Error de conexión:")
    print(e)
