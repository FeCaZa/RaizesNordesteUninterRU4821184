from app.Domain.cardapio import Cardapio
from app.Infrastructure.database import SessionLocal


class CardapioRepository:

    @staticmethod
    def listar_cardapio():
        db = SessionLocal()

        cardapio = db.query(Cardapio).all()

        db.close()

        return cardapio

    @staticmethod
    def listar_por_loja(id_loja):
        db = SessionLocal()

        cardapio = db.query(Cardapio).filter(
            Cardapio.id_loja == id_loja
        ).all()

        db.close()

        return cardapio

    @staticmethod
    def criar_cardapio(
            id_loja,
            nome_cardapio
    ):
        db = SessionLocal()

        cardapio = Cardapio(
            id_loja=id_loja,
            nome_cardapio=nome_cardapio
        )

        db.add(cardapio)
        db.commit()
        db.refresh(cardapio)
        db.close()

        return cardapio