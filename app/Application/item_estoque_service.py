from app.Infrastructure.item_estoque_repository import ItemEstoqueRepository


class ItemEstoqueService:
    @staticmethod
    def listar_item_estoque():

        return ItemEstoqueRepository.listar_item_estoque()

    @staticmethod
    def adicionar_item_estoque(
            id_estoque: int,
            id_produto: int,
            quantidade: int
    ):

        item = ItemEstoqueRepository.criar_item_estoque(
            id_estoque,
            id_produto,
            quantidade,
        )



        return item


