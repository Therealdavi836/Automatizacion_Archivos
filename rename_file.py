# Script para mover y renombrar archivos de una carpeta a otra con timestamp

import os
import shutil
from datetime import datetime

# Rutas de las carpetas
UPLOADS_DIR = "uploads"
PROCESADOS_DIR = "procesados"

def main():
    # Crear carpeta procesados si no existe
    if not os.path.exists(PROCESADOS_DIR):
        os.makedirs(PROCESADOS_DIR)
        print(f"✅ Carpeta creada: {PROCESADOS_DIR}")

    # Verificar archivos en uploads
    if not os.path.exists(UPLOADS_DIR):
        print(f"⚠️ La carpeta {UPLOADS_DIR} no existe.")
        return

    archivos = os.listdir(UPLOADS_DIR)
    if not archivos:
        print("📂 No se encontraron archivos nuevos en /uploads.")
        return

    resumen = []
    for archivo in archivos:
        ruta_origen = os.path.join(UPLOADS_DIR, archivo)

        if os.path.isfile(ruta_origen):
            # Separar nombre y extensión
            nombre, extension = os.path.splitext(archivo)
            
            # Generar timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            # Nuevo nombre con timestamp
            nuevo_nombre = f"{nombre}_{timestamp}{extension}"
            ruta_destino = os.path.join(PROCESADOS_DIR, nuevo_nombre)
            
            # Mover y renombrar
            shutil.move(ruta_origen, ruta_destino)
            resumen.append((archivo, nuevo_nombre))

    # Mostrar resumen
    print("\n📋 Resumen de archivos procesados:")
    for original, nuevo in resumen:
        print(f"   {original}  ➝  {nuevo}")

if __name__ == "__main__":
    main()