import os
import json

# 🔧 Carpetas a validar
CARPETAS = ["./docs", "./src"]

def validar_md(ruta):
    """Valida archivos .md: primera línea debe tener un título (#)."""
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            primera_linea = f.readline().strip()
            if not primera_linea.startswith("#"):
                return f"❌ {ruta}: El archivo .md debe comenzar con un título (#)."
    except Exception as e:
        return f"❌ {ruta}: Error al leer el archivo .md ({e})."
    return None

def validar_py(ruta):
    """Valida archivos .py: debe contener al menos una función o clase."""
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            contenido = f.read()
            if "def " not in contenido and "class " not in contenido:
                return f"❌ {ruta}: El archivo .py no contiene funciones ni clases."
    except Exception as e:
        return f"❌ {ruta}: Error al leer el archivo .py ({e})."
    return None

def validar_json(ruta):
    """Valida archivos .json: JSON válido y debe contener la clave 'name'."""
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            data = json.load(f)
            if "name" not in data:
                return f"❌ {ruta}: El archivo JSON no contiene la clave 'name'."
    except json.JSONDecodeError as e:
        return f"❌ {ruta}: JSON inválido ({e})."
    except Exception as e:
        return f"❌ {ruta}: Error al leer el archivo JSON ({e})."
    return None

def main():
    errores = []

    for carpeta in CARPETAS:
        if not os.path.exists(carpeta):
            print(f"⚠️ La carpeta {carpeta} no existe, se omite.")
            continue

        for root, _, files in os.walk(carpeta):
            for file in files:
                ruta = os.path.join(root, file)
                if file.endswith(".md"):
                    error = validar_md(ruta)
                elif file.endswith(".py"):
                    error = validar_py(ruta)
                elif file.endswith(".json"):
                    error = validar_json(ruta)
                else:
                    error = f"❌ {ruta}: Extensión no permitida."

                if error:
                    errores.append(error)

    # Resumen
    print("\n📋 Resultado de la validación:")
    if errores:
        for e in errores:
            print(e)
    else:
        print("✅ Todos los archivos cumplen con la estructura mínima requerida.")

if __name__ == "__main__":
    main()