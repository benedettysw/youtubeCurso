function login() {

    const correo = document.getElementById('correo').value;
    const clave = document.getElementById('clave').value; 

    if (!correo || !clave){
        alert("llene todos los campos");
        return;
    }

     // Validar correo
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(correo)) {
        alert("Correo inválido");
        return;
    }
	

    axios.post('/login', {
        correo,
        clave
    })

        .then(respuesta => {


            document.getElementById('correo').value = '';
            document.getElementById('clave').value = '';

            window.location.href = '/bienvenido'
        })

        .catch(error => {
            alert(error.response.data)
        })
}


