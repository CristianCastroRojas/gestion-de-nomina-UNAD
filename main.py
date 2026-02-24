import sys
import os

# Agregar la carpeta src al path para importar módulos
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from interfaz_login import LoginApp

if __name__ == "__main__":
    app = LoginApp()
    app.ejecutar()
