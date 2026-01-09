from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from config import settings

# Cria a engine do SQLAlchemy usando a URL do banco de dados das configurações
engine = create_engine(
    settings.DATABASE_URL, 
    # O argumento connect_args é necessário para o SQLite para permitir o uso em múltiplos threads
    connect_args={"check_same_thread": False}
)

# Cria uma fábrica de sessões (SessionLocal) que será usada para criar sessões de banco de dados
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Cria uma classe Base para os modelos ORM. Nossos modelos de dados herdarão desta classe.
Base = declarative_base()

def get_db():
    """
    Função de dependência do FastAPI para obter uma sessão de banco de dados.
    Garante que a sessão seja sempre fechada após a requisição.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
