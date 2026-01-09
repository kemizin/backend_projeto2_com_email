from pydantic import BaseModel, EmailStr

# Schema base para o usuário, com os campos que são seguros de serem expostos.
class UserBase(BaseModel):
    name: str
    email: EmailStr

# Schema para a criação de um novo usuário. Herda de UserBase e adiciona a senha.
class UserCreate(UserBase):
    password: str

# Schema para ler os dados de um usuário do banco.
# Herda de UserBase e adiciona o 'id'.
class User(UserBase):
    id: int

    model_config = {
        "from_attributes": True
    }

