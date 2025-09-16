import os

# 🔧 Configuración
CARPETA_BASE = "./archivos"  # Carpeta a escanear

def main():
    if not os.path.exists(CARPETA_BASE):
        print(f"⚠️ La carpeta {CARPETA_BASE} no existe.")
        return

    archivos_renombrados = []

    # Escaneo solo de archivos (no carpetas)
    for archivo in os.listdir(CARPETA_BASE):
        ruta_original = os.path.join(CARPETA_BASE, archivo)

        if os.path.isfile(ruta_original) and " " in archivo:
            nuevo_nombre = archivo.replace(" ", "_")
            ruta_nueva = os.path.join(CARPETA_BASE, nuevo_nombre)

            try:
                os.rename(ruta_original, ruta_nueva)
                archivos_renombrados.append((archivo, nuevo_nombre))
            except Exception as e:
                print(f"❌ Error al renombrar {archivo}: {e}")

    # Resumen
    if archivos_renombrados:
        print("\n📋 Resumen de archivos renombrados:")
        for original, nuevo in archivos_renombrados:
            print(f"   {original}  ➝  {nuevo}")
    else:
        print("📂 No se encontraron archivos con espacios en el nombre.")

if __name__ == "__main__":
    main()