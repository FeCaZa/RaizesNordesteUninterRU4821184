from sqlalchemy import Column,Integer,String,Float, ForeignKey
from app.Infrastructure.database import Base

class Pedido(Base):

    __tablename__ = "pedidos"

    id_pedido = Column(Integer,
                       primary_key=True,
                       autoincrement=True,
                       index=True)
    id_cliente = Column(
        Integer,
        ForeignKey("clientes.id_usuario"),
        nullable=False
    )

    data_pedido = Column(
        String,
        nullable=False
    )

    status = Column(
        String,
        nullable=False
    )

    canal_pedido = Column(
        String,
        nullable=False
    )

    valor_total = Column(
        Float,
        nullable=False
    )