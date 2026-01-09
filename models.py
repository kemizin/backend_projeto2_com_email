from sqlalchemy import Column, Integer, String
from database import Base
from passlib.context import CryptContext

# Contexto para hashing de senhas. Estamos usando bcrypt.
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class PasswordHelper:
    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        """Verifica se a senha em texto plano corresponde à senha hasheada."""
        return pwd_context.verify(plain_password, hashed_password)

    @staticmethod
    def get_password_hash(password: str) -> str:
        """Gera o hash de uma senha em texto plano."""
        # Truncate password to 72 bytes, as bcrypt has a limit
        truncated_password = password[:72]
        return pwd_context.hash(truncated_password)

class User(Base):
    """
    Modelo ORM para a tabela de usuários.
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
