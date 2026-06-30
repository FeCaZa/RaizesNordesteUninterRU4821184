from app.Infrastructure.produto_repository import ProdutoRepository


class ProdutoService:

    @staticmethod
    def listar_produtos():
        return ProdutoRepository.listar_produtos()

    @staticmethod
    def criar_produto(
        nome_produto: str,
        preco_unitario: float
    ):
        return ProdutoRepository.criar_produto(
            nome_produto,
            preco_unitario
        )