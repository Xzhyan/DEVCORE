import sys
import subprocess
import json
from pathlib import Path

# ui
from ui import alert, Colors


def read_json(json_path: Path) -> dict:
    """Faz a leitura de um arquivo .json"""

    try:
        with open(json_path, 'r', encoding='utf-8') as file:
            return json.load(file)

    except FileNotFoundError as e:
        alert('error', f"aquivo não encontrado: {e}")

    except json.JSONDecodeError as e:
        alert('error', f"json inválido: {e}")

    except OSError as e:
        alert('error', f"erro ao acessar o arquivo: {e}")


def write_json(json_path: Path, data: dict):
    """Escreve dados em um arquivo .json"""

    try:
        with open(json_path, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

    except FileNotFoundError as e:
        alert('error', f"aquivo não encontrado: {e}")

    except json.JSONDecodeError as e:
        alert('error', f"json inválido: {e}")

    except OSError as e:
        alert('error', f"erro ao acessar o arquivo: {e}")


def entry(normalize: bool = True) -> list:
    """Recebe as entras do usuário"""

    print(f'\n {Colors.TEXT_ONE}┏━({Colors.TEXT_THREE}@DevCore{Colors.TEXT_ONE})━[{Colors.TEXT_TWO}Xzhyan{Colors.TEXT_ONE}]')
    entries = input(f" {Colors.TEXT_ONE}┗━━━» {Colors.TEXT_TWO}")

    if not entries:
        raise ValueError("você precisa informar um comando válido, tente ( help ).")

    if normalize:
        entries = entries.lower()

    return entries.split()


def set_title(title: str):
    """Seta um título para a janela da ferramenta"""

    subprocess.run(f'title {title}')


def clear():
    """Limpa a tela da ferramenta"""

    subprocess.run('cls', shell=True)


def shutdown():
    """Finaliza a ferramenta"""

    alert('info', "finalizando a ferramenta...")
    sys.exit()

