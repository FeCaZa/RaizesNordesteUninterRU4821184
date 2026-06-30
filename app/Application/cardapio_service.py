from app.Infrastructure.cardapio_repository import CardapioRepository


class CardapioService:

    @staticmethod
    def criar_cardapio(
            id_loja,
            nome_cardapio
    ):
        return CardapioRepository.criar_cardapio(
            id_loja,
            nome_cardapio
        )

    @staticmethod
    def listar_cardapio():
        return CardapioRepository.listar_cardapio()

    @staticmethod
    def listar_por_loja(id_loja):
        return CardapioRepository.listar_por_loja(id_loja)