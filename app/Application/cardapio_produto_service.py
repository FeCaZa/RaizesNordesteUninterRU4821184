from app.Infrastructure.cardapio_produto_repository import CardapioProdutoRepository


class CardapioProdutoService:

    @staticmethod
    def criar_cardapio_produto(
            id_cardapio,
            id_produto
    ):
        return CardapioProdutoRepository.criar_cardapio_produto(
            id_cardapio,
            id_produto
        )

    @staticmethod
    def listar_cardapio_produto():
        return CardapioProdutoRepository.listar_cardapio_produto()

    @staticmethod
    def listar_por_cardapio(id_cardapio):
        return CardapioProdutoRepository.listar_por_cardapio(id_cardapio)