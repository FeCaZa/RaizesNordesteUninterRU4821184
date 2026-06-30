from app.Domain.funcionarios import Funcionario
from app.Domain.produtos import Produto
from app.Infrastructure.database import SessionLocal
from app.Domain.pagamento import Pagamento
from app.Domain.pedido_produto import PedidoProduto
from app.Domain.pedidos import Pedido
from app.Domain.item_estoque import ItemEstoque
from app.Domain.clientes import Cliente
from app.Domain.usuarios import Usuario

db = SessionLocal()

# Apaga respeitando as dependências
db.query(Pagamento).delete()
db.query(PedidoProduto).delete()
db.query(Pedido).delete()
db.query(ItemEstoque).delete()
db.query(Cliente).delete()
db.query(Usuario).delete()
db.query(Funcionario).delete()
db.query(Produto).delete()

db.commit()
db.close()

print("Banco limpo com sucesso!")