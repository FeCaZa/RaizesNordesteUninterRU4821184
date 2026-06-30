from app.Domain.pagamento import Pagamento
from app.Infrastructure.database import SessionLocal


class PagamentoRepository:

    @staticmethod
    def criar_pagamento(
            id_pedido,
            status,
            forma_pagamento,
            valor
    ):

        db = SessionLocal()

        pagamento = Pagamento(
            id_pedido=id_pedido,
            status=status,
            forma_pagamento=forma_pagamento,
            valor=valor
        )

        db.add(pagamento)
        db.commit()
        db.refresh(pagamento)
        db.close()

        return pagamento

    @staticmethod
    def listar_pagamentos():
        db = SessionLocal()

        pagamentos = db.query(Pagamento).all()

        db.close()

        return pagamentos