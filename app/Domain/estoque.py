from sqlalchemy import Column, Integer, ForeignKey
from app.Infrastructure.database import Base
class Estoque(Base):

    __tablename__ = "estoques"

    id_estoque = Column(Integer,
                        primary_key=True,
                        autoincrement=True,
                        index=True
    ,)

    id_loja = Column(
        Integer,
        ForeignKey("lojas.id_loja"),
        nullable=False
    )
