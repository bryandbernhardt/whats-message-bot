class Contact:
    def __init__(self, number):
        self.number = number

    def get_message(self):
        return f'Olá {self.name}! Essa é uma mensagem gerada =)'
    
def as_int(a):
    return int(a)