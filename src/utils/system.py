import sys
import subprocess

# ui
from ui import alert, Colors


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

