function registrar() {

    const nombreusuario = document.getElementById('nombreusuario').value;
    const correo = document.getElementById('correo').value;
    const clave = document.getElementById('clave').value; 

    if (!nombreusuario || !correo || !clave){
        alert("Llene todos los campos");
        return;
    }

     // Validar correo
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(correo)) {
        alert("Correo inválido");
        return;
    }
	

    axios.post('/registro', {
        nombreusuario,
        correo,
        clave
    })

        .then(respuesta => {
            alert(respuesta.data)


            document.getElementById('nombreusuario').value = '';
            document.getElementById('correo').value = '';
            document.getElementById('clave').value = '';
        })

        .catch(error => {
            alert(error)
        })
}


