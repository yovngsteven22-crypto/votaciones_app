from flask import Flask, render_template, request
import mysql.connector
import os
 
app = Flask(__name__)
 
def conectar_db():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        user=os.environ.get("DB_USER", "root"),
        password=os.environ.get("DB_PASSWORD", "#Sd512177926"),
        database=os.environ.get("DB_NAME", "votaciones_db"),
        port=int(os.environ.get("DB_PORT", 3306))
    )
 
@app.route('/')
def index():
    return render_template('index.html')
 
@app.route('/registro', methods=['GET', 'POST'])
def registro():
    conexion = conectar_db()
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("SELECT id, lugar FROM puestos_votacion")
    puestos = cursor.fetchall()
 
    if request.method == 'POST':
        numero = request.form['numero']
        nombre = request.form['nombre']
        puesto = request.form['puesto']
 
        sql = "INSERT INTO ciudadanos (identificacion, nombre, puesto_id) VALUES (%s, %s, %s)"
        cursor.execute(sql, (numero, nombre, puesto))
        conexion.commit()
        cursor.close()
        conexion.close()
        return render_template("exito.html")
 
    cursor.close()
    conexion.close()
    return render_template("registro.html", puestos=puestos)
 
@app.route('/consulta', methods=['GET', 'POST'])
def consulta():
    if request.method == 'POST':
        numero = request.form['numero']
        conexion = conectar_db()
        cursor = conexion.cursor(dictionary=True)
        sql = """
            SELECT c.identificacion, p.lugar, p.direccion, p.mesa, p.zona
            FROM ciudadanos c
            JOIN puestos_votacion p ON c.puesto_id = p.id
            WHERE c.identificacion = %s
        """
        cursor.execute(sql, (numero,))
        resultado = cursor.fetchone()
        cursor.close()
        conexion.close()
        return render_template('resultado.html', datos=resultado)
 
    return render_template('consulta.html')
 
if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))