from app.Domain.clientes import Cliente
from app.Infrastructure.database import SessionLocal

class ClienteRepository:

    @staticmethod
    def criar_cliente(id_usuario, pontos):

        db = SessionLocal()

        cliente = Cliente(
            id_usuario=id_usuario,
            pontos=pontos
        )

        db.add(cliente)
        db.commit()
        db.refresh(cliente)
        db.close()

        return cliente

    @staticmethod
    def listar_clientes():
        db = SessionLocal()

        clientes = db.query(Cliente).all()

        db.close()

        return clientes

    @staticmethod
    def adicionar_pontos(
            id_usuario,
            pontos
    ):

        db = SessionLocal()

        cliente = db.query(Cliente).filter(
            Cliente.id_usuario == id_usuario
        ).first()

        if cliente:
            cliente.pontos += pontos

            db.commit()

            db.refresh(cliente)

        db.close()

        return cliente


