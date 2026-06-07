# conftest.py - Configuración de pytest
# Este archivo le dice a pytest cuál es la carpeta raíz
# del proyecto para que pueda encontrar el módulo app.py

import sys
import os

# Agrega la carpeta raíz del proyecto al path de Python
# para que pytest pueda importar app.py desde cualquier lugar
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))