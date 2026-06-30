class VerificarEstoqueService:
    @staticmethod
    def verificar_disponibilidade(quantidade_estoque,
                                  quantidade_solicitada):

        if quantidade_estoque >= quantidade_solicitada:
            
            return True

        return False