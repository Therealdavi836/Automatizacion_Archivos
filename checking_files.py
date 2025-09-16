import os
import re

# 🔧 Carpetas a validar
CARPETAS = {
    "./docs": r"^guia_[a-z0-9_]+\.md$",   # patrón para docs
    "./src": r"^modulo_[a-z0-9_]+\.py$"   # patrón para src
}

def main():
    errores = []

    for carpeta, patron in CARPETAS.items():
        if not os.path.exists(carpeta):
            print(f"⚠️ La carpeta {carpeta} no existe, se omite.")
            continue

        regex = re.compile(patron)

        for root, _, files in os.walk(carpeta):
            for file in files:
                if not regex.match(file):
                    errores.append(file)

    # Resumen
    if errores:
        for archivo in errores:
            print(f"[ERROR] Nombre inválido: {archivo}")
    else:
        print("✅ Todos los nombres de archivos son válidos.")

if __name__ == "__main__":
    main()