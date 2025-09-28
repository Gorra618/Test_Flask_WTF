# __PIP LIST__
# Flask
# mysql-connector-python
# Flask-WTF
# email-validator

from flask import Flask,render_template,request,redirect,url_for
from forms import Persona
# import mysql.connector

app = Flask(__name__)

app.secret_key = "PatricioReyYSusRedonditosDeRicota"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/simple_form", methods=["GET","POST"])
def simple_form():
    if request.method == 'POST':
        return f"nombre= {request.form['nombre']} | Mail= {request.form['correo']} | telefono= {request.form['telefono']}"
    return render_template("simple_form.html")

@app.route("/object_form", methods=["GET","POST"])
def object_form():
    form = Persona()
    if form.validate_on_submit():
        return f"nombre= {request.form['nombre']} | Mail= {request.form['correo']} | telefono= {request.form['telefono']}"
    return render_template("object_form.html", form=form)

if __name__ == "__main__":
    app.run(debug=True,port=5000)