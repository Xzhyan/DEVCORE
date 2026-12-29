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

    # Texto
    TEXT_ONE = fg.RED
    TEXT_TWO = fg.LIGHTWHITE_EX


def alert(type_: str, text: str, brk_line: bool = False):
    """Padronização de alerta personalizados da ferramenta"""

    type_ = type_.lower() # normaliza o tipo para evitar erros

    types = {
        'success': Colors.SUCCESS,
        'error': Colors.ERROR,
        'warning': Colors.WARNING,
        'info': Colors.INFO
    }

    FG_ALERT = types(type_, Colors.INFO)

    print(f"{FG_ALERT}[{type_.upper()}] {Colors.TEXT_TWO}{text}")

