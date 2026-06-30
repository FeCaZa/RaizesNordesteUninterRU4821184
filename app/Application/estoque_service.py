from app.Infrastructure.estoque_repository import EstoqueRepository


class EstoqueService:

    @staticmethod
    def listar_estoque():
        return EstoqueRepository.listar_estoque()

    @staticmethod
    def criar_estoque(id_loja: int):
        return EstoqueRepository.criar_estoque(id_loja)