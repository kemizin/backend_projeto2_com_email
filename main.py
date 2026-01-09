from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from database import engine, Base
from api import users
import os

# Cria todas as tabelas no banco de dados se elas não existirem.
# Isso é feito na inicialização da aplicação.
Base.metadata.create_all(bind=engine)

# Cria a instância principal da aplicação FastAPI.
app = FastAPI()

# Inclui o roteador de usuários na aplicação.
# Todas as rotas definidas em `api.users` serão adicionadas.
app.include_router(users.router)

# Cria o diretório 'static' se ele não existir.
static_dir = "static"
if not os.path.exists(static_dir):
    os.makedirs(static_dir)

# Monta o diretório 'static' para servir arquivos estáticos.
# O `html=True` permite que o `index.html` seja servido na rota raiz ('/').
app.mount("/", StaticFiles(directory=static_dir, html=True), name="static")

