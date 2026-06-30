from sqlalchemy import Column, Integer, Float, ForeignKey

from app.Infrastructure.database import Base

class PedidoProduto(Base):

    __tablename__ = "pedido_produto"

    id_pedido_produto = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
        index=True
    )

    id_produto = Column(Integer,
                        ForeignKey("produtos.id_produto"),
                        nullable=False
                        )

    id_pedido = Column(Integer,
                       ForeignKey("pedidos.id_pedido"),
                       nullable=False
                       )

    quantidade = Column(Integer,
                        nullable=False)

    preco_unitario = Column(Float,
                            nullable=False)