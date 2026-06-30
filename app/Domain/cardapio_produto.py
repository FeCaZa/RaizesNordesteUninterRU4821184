from sqlalchemy import Column, Integer, ForeignKey
from app.Infrastructure.database import Base


class CardapioProduto(Base):

    __tablename__ = "cardapio_produto"

    id_cardapio_produto = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
        index=True
    )

    id_cardapio = Column(
        Integer,
        ForeignKey("cardapios.id_cardapio"),
        nullable=False
    )

    id_produto = Column(
        Integer,
        ForeignKey("produtos.id_produto"),
        nullable=False
    )