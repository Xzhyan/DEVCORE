import sys
import subprocess


def entry(normalize: bool = True):
    """Recebe as entras do usuário"""

    entries = input(" > ")

    if not entries:
        raise ValueError("você precisa informar algo...")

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

    sys.exit()

