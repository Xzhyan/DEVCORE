# commands
from commands.dispatch import dispatch

# core
from core.dependencies import check_all

# utils
from utils.system import clear, set_title, shutdown

# ui
from ui.banners import Banners


class Main:
    def __init__(self):
        # verifica as dependências
        check_all()

    def startup(self):
        clear()
        print(Banners.XZY_LOGO)
        print(Banners.CREDITS)

        # implementar verificação de dependencias
        self.running = True

        if self.running:
            dispatch()

        else:
            shutdown()


if __name__ == '__main__':
    tool = Main()

    try:
        tool.startup()

    except KeyboardInterrupt:
        print("ferramenta finalizada...")
