from conexion import db
from model.registro import Registro
from flask import Blueprint , request , session

from werkzeug.security import check_password_hash



proceso_login = Blueprint('proceso_login' , __name__)

@proceso_login.route('/login' ,methods=['POST'])
def registro():
    correo = request.json['correo']
    clave = request.json['clave']

    validar = Registro.query.filter_by(correo=correo).first()

    if validar is None:
        return "Ese correo no esta registrado" , 404
    
    if not check_password_hash(validar.clave , clave):
        return "Contraseña incorrecta" , 401 

    session['id_usuario'] = validar.id
    session['nombreUsuario'] = validar.nombreUsuario

   
    
    return "Login exitoso" , 200
    
