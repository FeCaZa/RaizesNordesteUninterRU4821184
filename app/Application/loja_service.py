from app.Infrastructure.loja_repository import LojaRepository


class LojaService:

    @staticmethod
    def criar_loja(
            endereco,
            nome_unidade
    ):

        return LojaRepository.criar_loja(
            endereco,
            nome_unidade
        )

    @staticmethod
    def listar_lojas():
        return LojaRepository.listar_lojas()