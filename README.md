# WhatsMessageBot
## Descrição
Seu bot para envio de mensagens automáticas.
Captura números dos grupos e envia mensagens a todo momento sem repetir os contatos!
## Rodando o projeto
```
# Clonar projeto
git clone https://github.com/AB-Company-LTDA/WhatsMessageBot.git

# Acessar pasta do projeto
cd WhatsMessageBot

# Instalar python na versão correta
pyenv install 3.13.0a1

# Definir versão python
pyenv local 3.13.0a1

# Iniciar ambiente virtual isolado
poetry shell

# Instalar dependências
poetry install

# Executar
poetry run dev
```
## Dev Setup
Extenções recomendadas (VSCode):
- Python
- Pylance
- Even Better TOML

Pre-requisitos:
- pyenv (gerenciador de versões)
- Poetry (gerenciador de pacotes)

Instalação:
```
# Certifique-se de rodar os comandos em um terminal com privilégios de administrador

# Instalar Poetry Windows shell
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -

# Instalar Poetry Mac/Linux
curl -sSL https://install.python-poetry.org | python3 -

# Instalar pyenv Windows shell
Invoke-WebRequest -UseBasicParsing -Uri "https://raw.githubusercontent.com/pyenv-win/pyenv-win/master/pyenv-win/install-pyenv-win.ps1" -OutFile "./install-pyenv-win.ps1"; &"./install-pyenv-win.ps1"

# Instalar pyenv Mac/Linux
curl https://pyenv.run | bash
```
É necessário fechar o terminal e reabri-lo para os comandos funcionarem.

Pode ser necessário adicionar no PATH das variáveis de ambiente.

Links úteis:
- https://python-poetry.org/docs/#installing-with-the-official-installer
- https://github.com/pyenv/pyenv?tab=readme-ov-file#installation