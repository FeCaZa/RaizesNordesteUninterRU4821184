
from sqlalchemy import Column, Integer,String, ForeignKey
from app.Infrastructure.database import Base

class Funcionario(Base):

    __tablename__ = "funcionarios"

    id_usuario = Column(
        Integer,
        ForeignKey("usuarios.id_usuario"),
        primary_key=True
    )

    id_loja = Column(
        Integer,
        ForeignKey("lojas.id_loja"),
        nullable=False)

    funcao = Column(
        String,
        nullable=False
    )