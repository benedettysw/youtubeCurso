from conexion import db , x

class Registro(db.Model):
    __tablename__ = "registros"

    id = db.Column(db.Integer,primary_key=True)
    nombreUsuario = db.Column(db.String(50) ,nullable=False)
    correo = db.Column(db.String(100) ,nullable=False)
    clave = db.Column(db.String(250) ,nullable=False)


    def __init__(self , nombreUsuario , correo , clave):
        self.nombreUsuario = nombreUsuario
        self.correo = correo
        self.clave = clave

