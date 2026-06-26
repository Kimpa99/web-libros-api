import os
import requests


def libros_de_muestra():
    return [
        {
            "titulo": "Cien años de soledad",
            "autor": "Gabriel García Márquez",
            "editorial": "Sudamericana",
            "fecha_publicacion": "1967",
            "descripcion": "Una saga familiar mágica que sigue a la familia Buendía en el pueblo ficticio de Macondo.",
            "portada": "https://covers.openlibrary.org/b/isbn/9788497592208-M.jpg"
        },
        {
            "titulo": "El Principito",
            "autor": "Antoine de Saint-Exupéry",
            "editorial": "Salamandra",
            "fecha_publicacion": "1943",
            "descripcion": "Un piloto perdido en el desierto encuentra a un pequeño príncipe que le cuenta historias sobre planetas y sabiduría.",
            "portada": "https://covers.openlibrary.org/b/isbn/9788498381815-M.jpg"
        },
        {
            "titulo": "1984",
            "autor": "George Orwell",
            "editorial": "Secker & Warburg",
            "fecha_publicacion": "1949",
            "descripcion": "Una novela distópica sobre un gobierno totalitario que controla la verdad y vigila a sus ciudadanos.",
            "portada": "https://covers.openlibrary.org/b/isbn/9780451524935-M.jpg"
        }
    ]


def obtener_libros(busqueda):

    url = "https://www.googleapis.com/books/v1/volumes"
    api_key = os.environ.get("GOOGLE_BOOKS_API_KEY")
    params = {"q": busqueda}
    if api_key:
        params["key"] = api_key

    try:

        respuesta = requests.get(
            url,
            params=params,
            timeout=10
        )

        respuesta.raise_for_status()

        datos = respuesta.json()

    except requests.RequestException as exc:
        mensaje = "Error al buscar libros. Mostrando libros de muestra."
        if hasattr(exc, "response") and exc.response is not None:
            try:
                datos = exc.response.json()
                error_info = datos.get("error")
                if isinstance(error_info, dict):
                    mensaje = error_info.get("message", mensaje)
                elif error_info:
                    mensaje = str(error_info)
            except ValueError:
                mensaje = f"Error {exc.response.status_code}: {exc.response.reason}. Mostrando libros de muestra."
        return libros_de_muestra(), mensaje

    libros = []

    for libro in datos.get("items", [])[:10]:

        info = libro.get("volumeInfo", {})

        imagenes = info.get("imageLinks", {})

        portada = (
            imagenes.get("large")
            or imagenes.get("medium")
            or imagenes.get("thumbnail")
            or ""
        )

        portada = portada.replace("http://", "https://")

        descripcion = info.get(
            "description",
            "No disponible"
        )

        if len(descripcion) > 500:
            descripcion = descripcion[:500] + "..."

        libros.append({
            "titulo": info.get(
                "title",
                "No disponible"
            ),
            "autor": ", ".join(
                info.get(
                    "authors",
                    ["No disponible"]
                )
            ),
            "editorial": info.get(
                "publisher",
                "No disponible"
            ),
            "fecha_publicacion": info.get(
                "publishedDate",
                "No disponible"
            ),
            "descripcion": descripcion,
            "portada": portada,
            "idioma": info.get("language", "No disponible"),
            "preview_link": info.get("previewLink", ""),
            "info_link": info.get("infoLink", "")
        })

    if not libros:
        return libros_de_muestra(), "No se encontraron libros para esa búsqueda. Aquí tienes algunos ejemplos."

    return libros, ""
