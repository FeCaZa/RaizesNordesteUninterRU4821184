# from app.Domain.funcionarios import Funcionario
#
# class funcionarioService:
#     @staticmethod
#     def listar_funcionarios():
#         return [
#             Funcionario(1,1,"Gerente"),
#             Funcionario(2, 2, "Gerente"),
#             Funcionario(3, 1, "Atendente")
#         ]
from app.Infrastructure.funcionario_repository import FuncionarioRepository
class FuncionarioService:
    @staticmethod
    def listar_funcionarios():

        return FuncionarioRepository.listar_funcionarios()
