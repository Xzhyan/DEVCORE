


class Short:
    def __int__(self):
        self.cmds = {
            'add': {
                'desc': "adicionar atalho",
                'usage': "add",
                'handler': self.add
            },
            'remove': {
                'desc': "remover atalho",
                'usage': "remove",
                'handler': self.remove
            },
            'list': {
                'desc': "listar os talhos",
                'usage': "list",
                'handler': self.list_
            }
        }

    def add(self):
        pass

    def remove(self):
        pass

    def list_(self):
        pass
    
    def dispatch(self):
        pass


SPECIAL_CMDS = {
    'short': {
        'desc': "finaliza a ferramenta",
        'usage': "exit",
        'handler': Short
    },
}