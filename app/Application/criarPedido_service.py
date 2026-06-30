from app.Domain.enums import StatusPedido
from app.Infrastructure.pedido_repository import PedidoRepository


class CriarPedidoService:

    @staticmethod
    def criar_pedido(
            id_cliente: int,
            data_pedido: str,
            canal_pedido: str,
            valor_total: float
    ):

        return PedidoRepository.criar_pedido(
            id_cliente,
            data_pedido,
            StatusPedido.AGUARDANDO_PAGAMENTO.value,
            canal_pedido,
            valor_total
        )