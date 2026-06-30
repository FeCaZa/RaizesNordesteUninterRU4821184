from sqlalchemy import Column, Integer, String, Float, ForeignKey
from app.Infrastructure.database import Base


class Pagamento(Base):

    __tablename__ = "pagamentos"

    id_pagamento = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    id_pedido = Column(Integer,
                       ForeignKey("pedidos.id_pedido"),
                       nullable=False
                       )

    status = Column(String,
                    nullable=False
                    )

    forma_pagamento = Column(String,
                             nullable=False
                             )

    valor = Column(Float,
                   nullable=False
                   )