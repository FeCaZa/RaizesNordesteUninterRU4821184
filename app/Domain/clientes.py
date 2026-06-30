from sqlalchemy import Column, Integer, ForeignKey
from app.Infrastructure.database import Base

class Cliente(Base):

    __tablename__ = "clientes"

    id_usuario = Column(
        Integer,
        ForeignKey("usuarios.id_usuario"),
        primary_key=True
    )

    pontos = Column(
            Integer,
            nullable=False,
            default=0
    )

