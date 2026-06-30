from sqlalchemy import Column, Integer
from app.Infrastructure.database import Base
from sqlalchemy import ForeignKey

class ItemEstoque(Base):

    __tablename__ = "item_estoque"

    id_item_estoque = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
        index=True
    )

    id_estoque = Column(
        Integer,
        ForeignKey("estoques.id_estoque"),
        nullable=False
    )

    id_produto = Column(
        Integer,
        ForeignKey("produtos.id_produto"),
        nullable=False
    )

    quantidade = Column(Integer,
                        nullable=False
                        )