from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField,PasswordField
from wtforms.validators import DataRequired,Email, Length

#Perosna como ejemplo de un formulario que obtiene los datos de una persona <=====3
class Persona(FlaskForm):
    #Campos para completar en el formulario
    #Nombre
    nombre = StringField("Nombre", validators=[
        DataRequired(),
        Length(max=10, min=3,message="Debe ser entre 3 y 10 letras gilaso")
    ])
    
    #Correo
    correo = StringField("Mail", validators=[
        DataRequired(),
        Email()
    ])
    
    #Telefono
    telefono = StringField ("Telefono", validators=[
        DataRequired(),
        Length(max=10, min=3 ,message="Debe ser entre 3 y 10 letras gilaso")
    ])
    
    #Boton de enviar
    submit = SubmitField('Enviar')