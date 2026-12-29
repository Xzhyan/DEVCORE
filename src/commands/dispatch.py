# utils
from utils.system import entry


def dispatch():
    while True:
        try:
            entry(normalize=True)


        except ValueError as e:
            print(e)

        except Exception as e:
            print(e)