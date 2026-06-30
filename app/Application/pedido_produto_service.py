from app.Domain.enums import StatusPedido
from app.Infrastructure.pedido_produto_repository import PedidoProdutoRepository
from app.Infrastructure.pedido_repository import PedidoRepository
from app.Infrastructure.item_estoque_repository import ItemEstoqueRepository


class PedidoProdutoService:

    @staticmethod
    def adicionar_produto(
            id_produto: int,
            id_pedido: int,
            quantidade: int,
            preco_unitario: float
    ):
        pedido = PedidoRepository.buscar_por_id(id_pedido)

        if pedido is None:
            return "PEDIDO_NAO_ENCONTRADO"

        if pedido.status == StatusPedido.PAGO.value:
            return "PEDIDO_PAGO"

        estoque = ItemEstoqueRepository.buscar_por_produto(
            id_produto
        )
        if estoque is None:
            return "PRODUTO_NAO_ENCONTRADO"

        if estoque.quantidade < quantidade:
            return "ESTOQUE_INSUFICIENTE"

        ItemEstoqueRepository.baixar_estoque(
            id_produto,
            quantidade
        )
        item = PedidoProdutoRepository.criar_pedido_produto(
            id_produto,
            id_pedido,
            quantidade,
            preco_unitario
        )

        total = PedidoProdutoService.calcular_total_pedido(
            id_pedido
        )

        PedidoRepository.atualizar_valor_total(
            id_pedido,
            total
        )

        return item

    @staticmethod
    def listar_pedido_produto():

        return PedidoProdutoRepository.listar_pedido_produto()

    @staticmethod
    def calcular_total_pedido(id_pedido):
        itens = PedidoProdutoRepository.listar_por_pedido(id_pedido)

        total = 0

        for item in itens:
            total += item.quantidade * item.preco_unitario

        return total