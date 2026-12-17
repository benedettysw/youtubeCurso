from conexion import *

from rutas import rutas

from model.registro import Registro

from endpoint.registro import proceso_registro
from endpoint.login import proceso_login



x.register_blueprint(proceso_registro)
x.register_blueprint(proceso_login)




with x.app_context():
    db.create_all()
        
if __name__ == "__main__":
    x.run(debug=True ,port=4500)
    