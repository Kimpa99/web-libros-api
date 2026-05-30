import requests

def obtener_libros(busqueda):

    url = f"https://www.googleapis.com/books/v1/volumes?q={busqueda}"

    respuesta = requests.get(url)
    datos = respuesta.json()

    libros = []

    for libro in datos.get("items", [])[:10]:

        info = libro.get("volumeInfo", {})

        titulo = info.get("title", "No disponible")

        autor = ", ".join(
            info.get("authors", ["No disponible"])
        )

        editorial = info.get(
            "publisher",
            "No disponible"
        )

        fecha_publicacion = info.get(
            "publishedDate",
            "No disponible"
        )

        portada = info.get(
            "imageLinks",
            {}
        ).get(
            "thumbnail",
            ""
        )

        descripcion = info.get(
            "description",
            "No disponible"
        )

        libros.append({
            "titulo": titulo,
            "autor": autor,
            "editorial": editorial,
            "fecha_publicacion": fecha_publicacion,
            "portada": portada,
            "descripcion": descripcion
        })

    return libros


# Prueba
libros = obtener_libros("python")

for libro in libros:
    print(f"Título: {libro['titulo']}")
    print(f"Autor: {libro['autor']}")
    print(f"Editorial: {libro['editorial']}")
    print(f"Fecha: {libro['fecha_publicacion']}")
    print(f"Portada: {libro['portada']}")
    print(f"Descripción: {libro['descripcion'][:150]}...")
    print("-" * 80)
