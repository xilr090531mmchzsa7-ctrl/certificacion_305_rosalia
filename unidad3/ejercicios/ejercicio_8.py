"""Eliminar un borrador y avisa si el archivo no existe."""

import os # Permite usar os.remove() para eliminar archivos.

try:
    # Busca el archivo en la carpeta de trabajo e intenta eliminarlo.
    os.remove("grupo_nuevo.txt")
except FileNotFoundError:
    # Si Python no encuentra el arhivo, muestra este aviso.
    print("El borrador ya no existe.")