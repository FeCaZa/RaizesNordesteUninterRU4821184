from app.Domain.produtos import Produto
from app.Infrastructure.database import SessionLocal


class ProdutoRepository:

    @staticmethod
    def criar_produto(
        nome_produto,
        preco_unitario
    ):

        db = SessionLocal()

        produto = Produto(
            nome_produto=nome_produto,
            preco_unitario=preco_unitario
        )

        db.add(produto)
        db.commit()
        db.refresh(produto)
        db.close()

        return produto

    @staticmethod
    def listar_produtos():
        db = SessionLocal()

        produtos = db.query(Produto).all()

        db.close()

        return produtos