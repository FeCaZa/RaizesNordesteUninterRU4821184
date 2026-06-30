from app.Infrastructure.pedido_repository import PedidoRepository

class PedidoService:

    @staticmethod
    def listar_pedidos():
        return PedidoRepository.listar_pedidos()

    @staticmethod
    def listar_por_canal(canal_pedido):
        return PedidoRepository.listar_por_canal(
            canal_pedido
        )