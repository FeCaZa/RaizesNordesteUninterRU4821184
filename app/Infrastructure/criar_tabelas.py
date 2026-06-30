from app.Infrastructure.database import engine, Base
from app.Domain.produtos import Produto
from app.Domain.usuarios import Usuario
from app.Domain.pedidos import Pedido
from app.Domain.pedido_produto import PedidoProduto
from app.Domain.pagamento import Pagamento
from app.Domain.clientes import Cliente
from app.Domain.loja import Loja
from app.Domain.funcionarios import Funcionario
from app.Domain.item_estoque import ItemEstoque
from app.Domain.estoque import Estoque
from app.Domain.cardapio import Cardapio
from app.Domain.cardapio_produto import CardapioProduto

Base.metadata.create_all(bind=engine)
