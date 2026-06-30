from app.Domain.enums import StatusPedido
from app.Infrastructure.pagamento_mock import PagamentoMock
from app.Infrastructure.pagamento_repository import PagamentoRepository
from app.Infrastructure.pedido_produto_repository import PedidoProdutoRepository
from app.Infrastructure.pedido_repository import PedidoRepository
from app.Infrastructure.cliente_repository import ClienteRepository

class PagamentoService:

    @staticmethod
    def realizar_pagamento(
            id_pedido: int,
            forma_pagamento: str,
            valor: float
    ):

        itens = PedidoProdutoRepository.listar_por_pedido(id_pedido)

        if not itens:
            return "PEDIDO_SEM_PRODUTOS"

        pedido = PedidoRepository.buscar_por_id(id_pedido)

        if pedido is None:
            return "PEDIDO_NAO_ENCONTRADO"

        if pedido.status == StatusPedido.PAGO.value:
            return "PEDIDO_PAGO"

        resposta = PagamentoMock.processar_pagamento(valor)

        if resposta["status"] == StatusPedido.APROVADO.value:

            pedido = PedidoRepository.buscar_por_id(id_pedido)


            if pedido:
                ClienteRepository.adicionar_pontos(
                    pedido.id_cliente,
                    int(valor)
                )

            pagamento = PagamentoRepository.criar_pagamento(
                id_pedido=id_pedido,
                status=StatusPedido.APROVADO.value,
                forma_pagamento=forma_pagamento,
                valor=valor
            )

            PedidoRepository.atualizar_status(
                id_pedido,
                StatusPedido.PAGO.value
            )

            return {
                "mensagem": "Pagamento realizado com sucesso.",
                "codigo_transacao": resposta["codigo_transacao"],
                "pagamento": pagamento
            }

        return "PAGAMENTO_RECUSADO"

    @staticmethod
    def listar_pagamentos():
        return PagamentoRepository.listar_pagamentos()

