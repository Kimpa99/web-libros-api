from flask import Flask, render_template, request
from api import obtener_libros, libros_de_muestra

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def inicio():

    libros = []
    mensaje = ""
    recomendaciones = libros_de_muestra()

    if request.method == "POST":

        busqueda = request.form.get("busqueda")

        if busqueda:
            libros, mensaje = obtener_libros(busqueda)

    return render_template(
        "index.html",
        libros=libros,
        recomendaciones=recomendaciones,
        mensaje=mensaje
    )

if __name__ == "__main__":
    app.run(debug=True)