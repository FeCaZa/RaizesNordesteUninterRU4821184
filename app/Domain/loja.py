from sqlalchemy import Column, Integer, String
from app.Infrastructure.database import Base

class Loja(Base):

    __tablename__ = "lojas"

    id_loja = Column(
        Integer,
        autoincrement=True,
        primary_key=True
    )

    endereco = Column(String,
                      nullable=False
                      )

    nome_unidade = Column(String,
                          nullable=False
                          )