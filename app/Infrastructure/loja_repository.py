from app.Domain.loja import Loja
from app.Infrastructure.database import SessionLocal


class LojaRepository:

    @staticmethod
    def criar_loja(
            endereco,
            nome_unidade
    ):

        db = SessionLocal()

        loja = Loja(
            endereco=endereco,
            nome_unidade=nome_unidade
        )

        db.add(loja)
        db.commit()
        db.refresh(loja)
        db.close()

        return loja

    @staticmethod
    def listar_lojas():

        db = SessionLocal()

        lojas = db.query(Loja).all()

        db.close()

        return lojas