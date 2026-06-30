from app.Domain.cardapio_produto import CardapioProduto
from app.Infrastructure.database import SessionLocal


class CardapioProdutoRepository:

    @staticmethod
    def criar_cardapio_produto(
            id_cardapio,
            id_produto
    ):
        db = SessionLocal()

        cardapio_produto = CardapioProduto(
            id_cardapio=id_cardapio,
            id_produto=id_produto
        )

        db.add(cardapio_produto)
        db.commit()
        db.refresh(cardapio_produto)
        db.close()

        return cardapio_produto

    @staticmethod
    def listar_cardapio_produto():
        db = SessionLocal()

        cardapio_produto = db.query(CardapioProduto).all()

        db.close()

        return cardapio_produto

    @staticmethod
    def listar_por_cardapio(id_cardapio):
        db = SessionLocal()

        produtos = db.query(CardapioProduto).filter(
            CardapioProduto.id_cardapio == id_cardapio
        ).all()

        db.close()

        return produtos