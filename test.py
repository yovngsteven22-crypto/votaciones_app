import mysql.connector

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="#Sd512177926",
    database="votaciones_db",
    port=3306
)

print("Conectado correctamente")