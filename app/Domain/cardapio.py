from sqlalchemy import Column, Integer, String, ForeignKey
from app.Infrastructure.database import Base


class Cardapio(Base):

    __tablename__ = "cardapios"

    id_cardapio = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
        index=True
    )

    id_loja = Column(
        Integer,
        ForeignKey("lojas.id_loja"),
        nullable=False
    )

    nome_cardapio = Column(
        String,
        nullable=False
    )