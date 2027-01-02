
# utils
from utils.system import clear, shutdown

# ui
from ui.console import list_commands


def help():
    """Comando de ajuda da ferramenta"""

    list_commands('Comandos básicos', DEFAULT_CMDS)


DEFAULT_CMDS = {
    'exit': {
        'desc': "finaliza a ferramenta",
        'usage': "exit",
        'handler': shutdown
    },
    'help': {
        'desc': "exibe o menu de ajuda da ferramenta",
        'usage': "help",
        'handler': help
    },
    'clear': {
        'desc': "limpa a tela da ferramenta",
        'usage': "clear",
        'handler': clear
    }
}
