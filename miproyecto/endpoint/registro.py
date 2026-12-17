from conexion import db
from model.registro import Registro
from flask import Blueprint , request

from werkzeug.security import generate_password_hash



proceso_registro = Blueprint('proceso_registro' , __name__)

@proceso_registro.route('/registro' ,methods=['POST'])
def registro():
    nombreusuario = request.json['nombreusuario']
    correo = request.json['correo']
    clave = request.json['clave']


    if Registro.query.filter_by(correo=correo).first():
        return "Ese correo ya esta registrado.." 
    
    if len(clave) <8 or len(clave) >15:
        return "Minimo 8 ,maximo 15 caracteres" 


    claveEncristada = generate_password_hash(clave)


    consulta_registro = Registro(nombreusuario , correo , claveEncristada)

    db.session.add(consulta_registro)
    db.session.commit()

    return "Usuario registrado exitosamente"





