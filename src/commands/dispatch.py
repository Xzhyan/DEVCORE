# utils
from utils.system import entry

# ui
from ui import alert

# commands
from .deafults import DEFAULT_CMDS

# core
from core.exceptions import CommandNotFoundError


def dispatch():
    while True:
        try:
            entries = entry(normalize=True)
            cmd = entries[0] # comando principal

            if cmd in DEFAULT_CMDS:
                DEFAULT_CMDS[cmd]['handler']()

            else:
                raise CommandNotFoundError("comando não encontrado!")

        except CommandNotFoundError as e:
            alert('error', str(e), True)

        except ValueError as e:
            alert('error', str(e), True)

        except Exception as e:
            alert('error', str(e), True)