from app.Infrastructure.pedido_repository import PedidoRepository

class AtualizarStatusPedidoService:

    @staticmethod
    def atualizar_status(
        id_pedido: int,
        novo_status: str
    ):

        status_validos = [
            "Aguardando Pagamento",
            "Pago",
            "Em Preparo",
            "Pronto",
            "Entregue",
            "Cancelado"
        ]

        if novo_status not in status_validos:
            return None

        return PedidoRepository.atualizar_status(
            id_pedido,
            novo_status
        )