from sqlalchemy import Column, Integer, String, Float
from app.Infrastructure.database import Base

class Produto(Base):

    __tablename__ = "produtos"

    id_produto = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
        index=True
    )

    nome_produto = Column(
        String,
        nullable=False
    )

    preco_unitario = Column(
        Float,
        nullable=False
    )