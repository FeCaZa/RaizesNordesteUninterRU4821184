from app.Domain.pedidos import Pedido

class aplicarPromocao:

    @staticmethod
    def aplicar_promocao(valor_compra: float):
        desconto = valor_compra * 0.1
        return {
            "valor_original":valor_compra,
            "valor_desconto":desconto,
            "valor_final":valor_compra - desconto
        }