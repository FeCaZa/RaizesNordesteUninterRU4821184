from app.Domain.pedido_produto import PedidoProduto
from app.Infrastructure.database import SessionLocal


class PedidoProdutoRepository:

    @staticmethod
    def criar_pedido_produto(
        id_produto,
        id_pedido,
        quantidade,
        preco_unitario
    ):

        db = SessionLocal()

        pedido_produto = PedidoProduto(
            id_produto=id_produto,
            id_pedido=id_pedido,
            quantidade=quantidade,
            preco_unitario=preco_unitario
        )

        db.add(pedido_produto)
        db.commit()
        db.refresh(pedido_produto)
        db.close()

        return pedido_produto

    @staticmethod
    def listar_pedido_produto():
        db = SessionLocal()

        pedido_produtos = db.query(PedidoProduto).all()

        db.close()

        return pedido_produtos

    @staticmethod
    def listar_por_pedido(id_pedido):
        db = SessionLocal()

        itens = db.query(PedidoProduto).filter(
            PedidoProduto.id_pedido == id_pedido
        ).all()

        db.close()

        return itens
