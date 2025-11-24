import os
import sys

# Текущая директория проекта
project_home = os.path.dirname(__file__)
if project_home not in sys.path:
    sys.path.append(project_home)

from src.main import app

application = app