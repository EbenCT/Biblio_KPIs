#!/usr/bin/env python3
"""
Script de configuración rápida para el sistema BI
Ayuda a configurar el host y puerto según el entorno
"""

import os
import sys

def create_config(host="127.0.0.1", port=8000, debug=True, cors_origins=None):
    """Crea el archivo config.py con los parámetros especificados"""
    
    if cors_origins is None:
        cors_origins = [
            f"http://localhost:{port}",
            f"http://127.0.0.1:{port}",
        ]
        if host not in ["127.0.0.1", "localhost"]:
            cors_origins.append(f"http://{host}:{port}")
    
    config_content = f'''# Configuración generada automáticamente
# Modificar según necesidades

# Configuración del servidor
HOST = "{host}"
PORT = {port}
DEBUG = {debug}

# URLs base
BASE_URL = f"http://{{HOST}}:{{PORT}}"

# Configuración CORS
CORS_ORIGINS = {cors_origins}

# Configuración de archivos estáticos
STATIC_DIR = "static"
STATIC_URL_PATH = "/static"

# Configuración de datos
DATA_DIR = "data"
'''
    
    with open("config.py", "w", encoding="utf-8") as f:
        f.write(config_content)
    
    print(f"✅ Archivo config.py creado exitosamente")
    print(f"🌐 Host: {host}")
    print(f"🔌 Puerto: {port}")
    print(f"🐛 Debug: {debug}")
    print(f"🔗 URL: http://{host}:{port}")

def main():
    """Función principal del script"""
    print("🔧 Configurador del Sistema BI de Biblioteca")
    print("=" * 50)
    
    # Detectar entorno
    print("\nSelecciona el entorno:")
    print("1. Desarrollo local (127.0.0.1:8000)")
    print("2. Desarrollo en red (0.0.0.0:8000)")
    print("3. Producción (0.0.0.0:80)")
    print("4. Configuración personalizada")
    
    try:
        choice = input("\nOpción (1-4): ").strip()
        
        if choice == "1":
            create_config("127.0.0.1", 8000, True)
        elif choice == "2":
            create_config("0.0.0.0", 8000, True)
        elif choice == "3":
            create_config("0.0.0.0", 80, False)
        elif choice == "4":
            host = input("Host (default: 127.0.0.1): ").strip() or "127.0.0.1"
            port = int(input("Puerto (default: 8000): ").strip() or "8000")
            debug = input("¿Modo debug? (y/N): ").strip().lower() == 'y'
            create_config(host, port, debug)
        else:
            print("❌ Opción inválida")
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\n❌ Configuración cancelada")
        sys.exit(1)
    except ValueError as e:
        print(f"❌ Error en los datos ingresados: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()