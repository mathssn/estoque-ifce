from sqlalchemy import Column, Integer, String, Date, Enum, ForeignKey, TIMESTAMP, text
from app.database.base import Base, StatusEnum
import enum

class NivelAcessoEnum(str, enum.Enum):
    superusuario = "Superusuario"
    admin = "Admin"
    editor = "Editor"
    leitor = "Leitor"



class Usuario(Base):
    __tablename__ = "usuario"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    senha = Column(String(255), nullable=False)
    data_nascimento = Column(Date, nullable=False)
    status = Column(Enum(StatusEnum), nullable=False, default=StatusEnum.ativo)



class LogLogin(Base):
    __tablename__ = 'log_login'

    id = Column(Integer, primary_key=True, autoincrement=True)
    usuario_id = Column(Integer, ForeignKey("usuario.id"), nullable=True)
    email = Column(String(255), nullable=True)
    data_hora = Column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))
    status = Column(String(20), nullable=True)

