# LIBS
import tkinter as tk

# HABILITAR RELATIVE IMPORTS
import sys
from pathlib import Path
file = Path(__file__).resolve()
parent, root = file.parent, file.parents[1]
sys.path.append(str(root))

# COMPONENTS
from controller.contact_controller import ContactController

def send():
  ContactController.start(groupNameEntry.get(), messageText.get("1.0","end-1c"))

# JANELA
window = tk.Tk()
window.title('Whatsmessage Bot')
window.geometry('400x300')

# NOME DO GRUPO
groupNameLabel = tk.Label(text='Nome do grupo:')
groupNameEntry = tk.Entry(width=30)

# MENSAGEM
messageLabel = tk.Label(text="Mensagem:")
messageText = tk.Text(height=10, width=50)

# ADMIN DO GRUPO
switch_var: bool = False
switchComponent = tk.Checkbutton(text='Admin do Grupo', variable=switch_var)

#SAIR
quitButton = tk.Button(text="Sair", command=window.destroy)

# INICIAR
sendButton = tk.Button(text="Iniciar", command=send)

groupNameLabel.pack()
groupNameEntry.pack()
switchComponent.pack()
messageLabel.pack()
messageText.pack()

buttonFrame = tk.Frame(window)
buttonFrame.pack(pady=10)

quitButton.pack(side=tk.LEFT, padx=5)
sendButton.pack(side=tk.RIGHT, padx=5)


window.mainloop()