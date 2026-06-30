from app.Domain.pedidos import Pedido
from app.Infrastructure.database import SessionLocal

class PedidoRepository:

    @staticmethod
    def criar_pedido(
        id_cliente,
        data_pedido,
        status,
        canal_pedido,
        valor_total
    ):

        db = SessionLocal()

        pedido = Pedido(
            id_cliente=id_cliente,
            data_pedido=data_pedido,
            status=status,
            canal_pedido=canal_pedido,
            valor_total=valor_total
        )

        db.add(pedido)
        db.commit()
        db.refresh(pedido)
        db.close()

        return pedido

    @staticmethod
    def listar_pedidos():
        db = SessionLocal()

        pedidos = db.query(Pedido).all()

        db.close()

        return pedidos

    @staticmethod
    def buscar_por_id(id_pedido):
        db = SessionLocal()

        pedido = db.query(Pedido).filter(
            Pedido.id_pedido == id_pedido
        ).first()

        db.close()

        return pedido

    @staticmethod
    def listar_por_canal(canal_pedido):

        db = SessionLocal()

        pedidos = db.query(Pedido).filter(
            Pedido.canal_pedido == canal_pedido
        ).all()

        db.close()

        return pedidos
    @staticmethod
    def atualizar_valor_total(id_pedido, novo_valor):

        db = SessionLocal()

        pedido = db.query(Pedido).filter(
            Pedido.id_pedido == id_pedido
        ).first()

        if pedido:
            pedido.valor_total = novo_valor
            db.commit()
            db.refresh(pedido)

        db.close()

        return pedido

    @staticmethod
    def atualizar_status(id_pedido, novo_status):
        db = SessionLocal()

        pedido = db.query(Pedido).filter(
            Pedido.id_pedido == id_pedido
        ).first()

        if pedido:
            pedido.status = novo_status
            db.commit()
            db.refresh(pedido)

        db.close()

        return pedido