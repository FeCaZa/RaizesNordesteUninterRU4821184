from app.Domain.estoque import Estoque
from app.Infrastructure.database import SessionLocal


class EstoqueRepository:

    @staticmethod
    def criar_estoque(id_loja):
        db = SessionLocal()

        estoque = Estoque(
            id_loja=id_loja
        )

        db.add(estoque)
        db.commit()
        db.refresh(estoque)
        db.close()

        return estoque

    @staticmethod
    def listar_estoque():
        db = SessionLocal()

        estoque = db.query(Estoque).all()

        db.close()

        return estoque