from conexion import x , render_template
from flask import session , redirect

@x.route('/')
def inicio():
    return render_template('index.html')

@x.route('/login')
def login():
    return render_template('login.html')

@x.route('/formulario')
def productos():
    return render_template('formulario.html')

# @x.route('/bienvenido')
# def loginexitoso():
#     if 'id_usuario' not in session:
#         return redirect('/')
#     return render_template('bienvenido.html' , nombreUsuario=session["nombreUsuario"])

@x.route('/bienvenido')
def loginexitoso():
    if 'id_usuario' not in session:
    return render_template('bienvenido.html')


@x.route('/salir')
def logout():
    session.clear()
    return redirect('/')







