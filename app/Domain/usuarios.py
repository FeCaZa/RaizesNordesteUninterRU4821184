from sqlalchemy import Column, Integer, String
from app.Infrastructure.database import Base
class Usuario(Base):
    __tablename__ = "usuarios"

    id_usuario = Column(Integer,
                       primary_key= True,
                        autoincrement=True,
                        index=True)
    nome = Column(String,
                  nullable=False
                  )

    email = Column(String,
                   nullable=False,
                   unique= True
                   )

    telefone = Column(String,
                      nullable=False
                      )

    senha = Column(String,
                   nullable=False
                   )

    tipo_usuario = Column(String,
                          nullable=False
                          )
