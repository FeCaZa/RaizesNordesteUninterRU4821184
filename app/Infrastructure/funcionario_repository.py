from app.Domain.funcionarios import Funcionario
from app.Infrastructure.database import SessionLocal


class FuncionarioRepository:

    @staticmethod
    def criar_funcionario(id_usuario,
                          id_loja,
                          funcao):

        db = SessionLocal()

        funcionario = Funcionario(
            id_usuario=id_usuario,
            id_loja=id_loja,
            funcao=funcao
        )

        db.add(funcionario)
        db.commit()
        db.refresh(funcionario)
        db.close()

        return funcionario
    @staticmethod
    def listar_funcionarios():
        db = SessionLocal()

        funcionarios = db.query(Funcionario).all()

        db.close()

        return funcionarios