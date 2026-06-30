from app.Domain.item_estoque import ItemEstoque
from app.Infrastructure.database import SessionLocal


class ItemEstoqueRepository:

    @staticmethod
    def listar_item_estoque():
        db = SessionLocal()

        itens = db.query(ItemEstoque).all()

        db.close()

        return itens

    @staticmethod
    def buscar_por_produto(id_produto):
        db = SessionLocal()

        item = db.query(ItemEstoque).filter(
            ItemEstoque.id_produto == id_produto
        ).first()

        db.close()

        return item

    @staticmethod
    def baixar_estoque(id_produto, quantidade):
        db = SessionLocal()

        item = db.query(ItemEstoque).filter(
            ItemEstoque.id_produto == id_produto
        ).first()

        if item and item.quantidade >= quantidade:
            item.quantidade -= quantidade

            db.commit()
            db.refresh(item)

        db.close()

        return item

    @staticmethod
    def criar_item_estoque(
        id_estoque,
        id_produto,
        quantidade,
    ):

        db = SessionLocal()

        item_estoque = ItemEstoque(
            id_estoque=id_estoque,
            id_produto=id_produto,
            quantidade=quantidade
        )

        item = db.query(ItemEstoque).filter(
            ItemEstoque.id_produto == id_produto
        ).first()

        if item:
            item.quantidade += quantidade
            db.commit()
            db.refresh(item)
            db.close()

            return item


        else:

            db.add(item_estoque)
            db.commit()
            db.refresh(item_estoque)
            db.close()

        return item_estoque


