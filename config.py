# Configuración para servidor en la nube
# IP: 64.227.59.183 Puerto: 8010

# Configuración del servidor
HOST = "0.0.0.0"  # Escucha en todas las interfaces del servidor
PORT = 8010
DEBUG = False  # Producción, sin debug

# IP pública para el frontend (la que ve el navegador)
PUBLIC_HOST = "64.227.59.183"

# URLs base - Usar IP pública para el frontend
BASE_URL = f"http://{PUBLIC_HOST}:{PORT}"

# Configuración CORS - Incluye tu IP pública
CORS_ORIGINS = [
    'http://localhost:8010',
    'http://127.0.0.1:8010',
    'http://0.0.0.0:8010',
    'http://64.227.59.183:8010',  # Tu IP pública
    'https://64.227.59.183:8010',  # Por si usas HTTPS más adelante
]

# Configuración de archivos estáticos
STATIC_DIR = "static"
STATIC_URL_PATH = "/static"

# Configuración de datos
DATA_DIR = "data"
