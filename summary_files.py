import os
from datetime import datetime

# 🔧 Archivos y carpetas base
README = "README.md"
REQS = "requirements.txt"
SRC_DIR = "./src"
SUMMARY = "summary.md"

def obtener_titulo_readme():
    """Extraer el título (primera línea) del README.md"""
    if not os.path.exists(README):
        return "Proyecto sin título (README.md no encontrado)"
    with open(README, "r", encoding="utf-8") as f:
        primera_linea = f.readline().strip()
    return primera_linea if primera_linea else "Proyecto sin título"

def obtener_dependencias():
    """Obtener dependencias desde requirements.txt"""
    if not os.path.exists(REQS):
        return ["(No se encontró requirements.txt)"]
    with open(REQS, "r", encoding="utf-8") as f:
        deps = [line.strip() for line in f if line.strip()]
    return deps if deps else ["(Sin dependencias listadas)"]

def obtener_archivos_src():
    """Listar archivos .py en /src con fecha de última modificación"""
    archivos_info = []
    if not os.path.exists(SRC_DIR):
        return ["(No se encontró la carpeta /src)"]

    for root, _, files in os.walk(SRC_DIR):
        for file in files:
            if file.endswith(".py"):
                ruta = os.path.join(root, file)
                ruta_rel = os.path.relpath(ruta, ".")
                ultima_mod = datetime.fromtimestamp(os.path.getmtime(ruta)).strftime("%Y-%m-%d %H:%M:%S")
                archivos_info.append(f"- `{ruta_rel}` (última modificación: {ultima_mod})")

    return archivos_info if archivos_info else ["(No hay archivos .py en /src)"]

def generar_summary():
    """Generar el archivo summary.md"""
    titulo = obtener_titulo_readme()
    deps = obtener_dependencias()
    archivos = obtener_archivos_src()

    contenido = [
        f"# {titulo}\n",
        "## 📦 Dependencias",
        "\n".join(f"- {dep}" for dep in deps),
        "\n## 📂 Archivos en /src",
        "\n".join(archivos)
    ]

    with open(SUMMARY, "w", encoding="utf-8") as f:
        f.write("\n".join(contenido))

    print(f"✅ Archivo {SUMMARY} generado exitosamente.")

if __name__ == "__main__":
    generar_summary()