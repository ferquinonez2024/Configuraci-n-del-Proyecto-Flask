from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)

# Rutas para el manejo de archivos TXT

@app.route('/guardar_txt', methods=['GET', 'POST'])
def guardar_txt():
    if request.method == 'POST':
        dato = request.form['dato']
        with open('datos/datos.txt', 'a') as f:
            f.write(dato + '\n')
        return redirect(url_for('leer_txt'))
    return render_template('formulario.html', tipo_archivo='TXT')

@app.route('/leer_txt')
def leer_txt():
    datos = []
    if os.path.exists('datos/datos.txt'):
        with open('datos/datos.txt', 'r') as f:
            datos = [line.strip() for line in f.readlines()]
    return render_template('resultado.html', tipo_archivo='TXT', datos=datos)
