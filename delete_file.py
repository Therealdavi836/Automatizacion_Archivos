import os
import time
from datetime import datetime, timedelta

# 🔧 Configuración
BASE_DIR = "./logs"       # Carpeta base a escanear
DIAS = 7                  # Archivos más antiguos que X días serán borrados
EXTENSIONES = (".tmp", ".log")  # Extensiones a borrar

def main():
    if not os.path.exists(BASE_DIR):
        print(f"⚠️ La carpeta {BASE_DIR} no existe.")
        return

    # Tiempo límite
    limite_tiempo = time.time() - (DIAS * 86400)  # 86400 seg = 1 día

    archivos_borrados = []

    # Escaneo recursivo
    for root, _, files in os.walk(BASE_DIR):
        for file in files:
            if file.endswith(EXTENSIONES):
                ruta = os.path.join(root, file)
                ultima_mod = os.path.getmtime(ruta)
                
                # Verificar si excede el límite
                if ultima_mod < limite_tiempo:
                    try:
                        os.remove(ruta)
                        archivos_borrados.append(ruta)
                    except Exception as e:
                        print(f"❌ Error al borrar {ruta}: {e}")

    # Resumen
    print("\n📋 Resumen del borrado de archivos:")
    print(f"   Total eliminados: {len(archivos_borrados)}")
    for ruta in archivos_borrados:
        print(f"   🗑️ {ruta}")

if __name__ == "__main__":
    main()