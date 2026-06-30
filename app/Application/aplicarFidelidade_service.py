class AplicarFidelidadeService:
    @staticmethod
    def aplicar_fidelidade(valor_compra: float):
         pontos = int(valor_compra//10)

         return {
             "valor_compra": valor_compra,
             "pontos": pontos
         }

    def resgatar_pontos(valor_compra: float,
                        pontos_cliente: int,
                        pontos_utilizados: int):
        if pontos_utilizados > pontos_cliente:
            return False

        desconto = pontos_utilizados/10
        valor_final = valor_compra - desconto

        if valor_final < 0:
            valor_final = 0

        return {
            "valor_compra": valor_compra,
            "desconto": desconto,
            "valor_final": valor_final,
            "pontos_restantes": pontos_cliente - pontos_utilizados
        }

