from sqlalchemy.orm import Session
import models
import schemas

def get_user_by_email(db: Session, email: str):
    """
    Busca um usuário no banco de dados pelo seu e-mail.
    """
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    """
    Cria um novo usuário no banco de dados.
    A senha em texto plano é hasheada antes de ser salva.
    """
    hashed_password = models.PasswordHelper.get_password_hash(user.password)
    db_user = models.User(
        email=user.email,
        name=user.name,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
