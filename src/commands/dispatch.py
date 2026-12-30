# utils
from utils.system import entry

# ui
from ui import alert


def dispatch():
    while True:
        try:
            entry(normalize=True)

        except ValueError as e:
            alert('error', str(e), True)

        except Exception as e:
            alert('error', str(e), True)