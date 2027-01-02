import time
from pathlib import Path

# core
from .constants import SHORTS_JSON

# utils
from utils.system import write_json


def check_all() -> bool:
    """Verifica as dependências necessárias para a ferramenta"""

    # verifica a existencia do arquivo de atalhos e cria se necessário
    if not SHORTS_JSON.is_file():
        data = {'app': {}, 'dir': {}}

        write_json(SHORTS_JSON, data)

    return True
