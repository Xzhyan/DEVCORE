from colorama import Fore as fg


class Colors:
    # Alertas
    SUCCESS = fg.GREEN
    ERROR = fg.RED
    WARNING = fg.YELLOW
    INFO = fg.BLUE

    # UI da ferramenta
    UI_ONE = fg.RED
    UI_TWO = fg.LIGHTWHITE_EX
    UI_THREE = fg.WHITE

    # Texto
    TEXT_ONE = fg.RED
    TEXT_TWO = fg.LIGHTWHITE_EX
    TEXT_THREE = fg.WHITE


def alert(type_: str, text: str, brk_line: bool = False):
    """Padronização de alerta personalizados da ferramenta"""

    type_ = type_.lower() # normaliza o tipo para evitar erros

    types = {
        'success': Colors.SUCCESS,
        'error': Colors.ERROR,
        'warning': Colors.WARNING,
        'info': Colors.INFO
    }

    FG_ALERT = types.get(type_, Colors.INFO)

    # simula uma quebra de linha
    if brk_line:
        print()

    print(f"{FG_ALERT}[{type_.upper()}] {Colors.TEXT_TWO}{text}")


def list_commands(name: str, cmds: dict):
    """Lista de forma organizada e visual os comandos passados em (cmds)"""

    print(f'\n {Colors.UI_ONE}┏━( {Colors.TEXT_TWO}{name} {Colors.UI_ONE})━┓')

    for cmd, data in cmds.items():
        print(f' {Colors.UI_ONE}┣┳» {Colors.SUCCESS}{cmd}')
        print(f' {Colors.UI_ONE}┃┣━ {Colors.TEXT_THREE}desc: {Colors.TEXT_TWO}{data['desc']}')
        print(f' {Colors.UI_ONE}┃┗━ {Colors.TEXT_THREE}usage: {Colors.TEXT_TWO}{data['usage']}')

    print(f' {Colors.UI_ONE}┗━•')