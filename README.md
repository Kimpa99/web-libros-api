# 📚 Buscador de Libros

Una aplicación web simple built con Flask para buscar libros usando la API de Google Books.

## Características

- 🔍 Busca libros por título en inglés o español
- 📖 Ve información de libros reales (autor, editorial, fecha, descripción)
- 🖼️ Descarga de portadas
- 🔗 Enlaces a vista previa e información en Google Books
- 📚 Sección de recomendaciones permanente
- 💾 Fallback a libros de ejemplo si la API no responde

## Instalación

1. Clona el repositorio:
```bash
git clone https://github.com/Kimpa99/web-libros-api.git
cd web-libros-api
```

2. Crea un entorno virtual:
```bash
python -m venv .venv
```

3. Activa el entorno virtual:
   - **Windows (PowerShell):**
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   - **Windows (CMD):**
   ```cmd
   .venv\Scripts\activate.bat
   ```
   - **Mac/Linux:**
   ```bash
   source .venv/bin/activate
   ```

4. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Uso

1. Ejecuta la aplicación:
```bash
python app.py
```

2. Abre tu navegador en:
```
http://127.0.0.1:5000
```

3. Busca libros por título (ej: "Harry Potter", "Cien años de soledad")

## Configuración (Opcional)

Para usar tu propia clave de Google Books API:

1. Crea un proyecto en [Google Cloud Console](https://console.cloud.google.com)
2. Activa la API de Google Books
3. Crea una clave de API
4. En PowerShell, establece la variable de entorno:
```powershell
setx GOOGLE_BOOKS_API_KEY "TU_CLAVE_AQUI"
```
5. Reinicia la aplicación

## Estructura del Proyecto

```
web-libros-api/
├── app.py                  # Aplicación principal con rutas Flask
├── api.py                  # Funciones para consultar Google Books API
├── requirements.txt        # Dependencias del proyecto
├── templates/
│   └── index.html          # Plantilla HTML con Jinja2
├── .gitignore              # Archivos a ignorar en Git
└── README.md               # Este archivo
```

## Tecnologías

- **Backend:** Flask 3.1.3
- **HTTP Client:** Requests 2.34.2
- **API:** Google Books API
- **Frontend:** HTML5 + CSS3 (Jinja2 templates)
- **Python:** 3.13+

## Notas

- La primera búsqueda puede ser lenta mientras Google Books responde
- Si se agota la cuota de la API, la app muestra libros de ejemplo
- Los enlaces de vista previa solo funcionan para libros con preview disponible

## Contribuciones

Las contribuciones son bienvenidas. Por favor, abre un issue o haz un pull request.

## Licencia

Este proyecto es de código abierto bajo la licencia MIT.
