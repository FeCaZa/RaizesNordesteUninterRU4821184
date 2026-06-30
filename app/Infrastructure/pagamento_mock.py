class PagamentoMock:

    @staticmethod
    def processar_pagamento(valor: float):

        return {
            "status": "Aprovado",
            "valor": valor,
            "codigo_transacao": "LKJ123"
        }