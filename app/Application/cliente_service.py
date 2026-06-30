from app.Domain.clientes import Cliente
from app.Infrastructure.cliente_repository import ClienteRepository


class ClienteService:
    @staticmethod
    def listar_clientes():

        return ClienteRepository.listar_clientes()

    @staticmethod
    def criar_cliente(
            id_usuario: int,
            pontos: int
    ):
        return ClienteRepository.criar_cliente(
            id_usuario,
            pontos
        )