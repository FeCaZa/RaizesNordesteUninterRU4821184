from fastapi import FastAPI, HTTPException, status
#uvicorn main:app --reload --port 8001

from app.Domain.enums import CanalPedido, StatusPedido, TipoUsuario
from app.Application.atualizarStatusPedido_service import AtualizarStatusPedidoService
from app.Application.login_service import LoginService
from app.Application.pedido_service import PedidoService
from app.Application.produto_service import ProdutoService
from app.Application.usuario_service import UsuarioService
from app.Application.pagamento_service import PagamentoService
from app.Application.item_estoque_service import ItemEstoqueService
from app.Application.estoque_service import EstoqueService
from app.Application.loja_service import LojaService
from app.Application.cardapio_service import CardapioService
from app.Application.cardapio_produto_service import CardapioProdutoService
from app.Application.cliente_service import ClienteService
from app.Application.funcionario_service import FuncionarioService
from app.Application.criarPedido_service import CriarPedidoService
from app.Application.pedido_produto_service import PedidoProdutoService


app = FastAPI()


@app.get("/")
def inicio():
    return {
        "api": "Raízes do Nordeste",
        "versao": "1.0"
    }

@app.post("/login") #temporario
def login(email: str, senha: str):

    autenticado = LoginService.autenticar(
        email,
        senha
    )

    if not autenticado:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou senha inválidos."
        )
    return {
        "mensagem": "Login realizado com sucesso."
    }
@app.get("/clientes")
def listar_clientes():
    clientes = ClienteService.listar_clientes()
    return [
        {
            "id_usuario": i.id_usuario,
            "pontos": i.pontos
        }
        for i in clientes
    ]
@app.get("/usuarios")
def listar_usuarios():
    usuarios = UsuarioService.listar_usuarios()

    return [
        {
            "id": u.id_usuario,
            "nome": u.nome,
            "email": u.email,
            "telefone": u.telefone,
            "tipo_usuario": u.tipo_usuario
        }
        for u in usuarios
    ]

@app.post("/usuarios",status_code=status.HTTP_201_CREATED)
def criar_usuario(
    nome: str,
    email: str,
    telefone: str,
    senha: str,
    tipo_usuario: TipoUsuario
):

    usuario = UsuarioService.criar_usuario(
        nome,
        email,
        telefone,
        senha,
        tipo_usuario.value
    )

    return {
        "id_usuario": usuario.id_usuario,
        "nome": usuario.nome,
        "email": usuario.email,
        "telefone": usuario.telefone,
        "tipo_usuario": usuario.tipo_usuario
    }
@app.post("/clientes",status_code=status.HTTP_201_CREATED)
def criar_cliente(
    id_usuario: int,
    pontos: int = 0
):
    cliente = ClienteService.criar_cliente(
        id_usuario,
        pontos
    )

    return {
        "id_usuario": cliente.id_usuario,
        "pontos": cliente.pontos
    }

@app.get("/funcionarios")
def listar_funcionarios():
    Funcionario = FuncionarioService.listar_funcionarios()
    return [
        {
            "id_usuario": i.id_usuario,
            "id_loja": i.id_loja,
            "funcao": i.funcao
        }
        for i in Funcionario
    ]


@app.get("/produtos")
def listar_produtos():
    produtos = ProdutoService.listar_produtos()

    return [
        {
            "id": p.id_produto,
            "nome": p.nome_produto,
            "valor": p.preco_unitario
        }
        for p in produtos
    ]

@app.post("/produtos",status_code=status.HTTP_201_CREATED)
def criar_produto(
    nome_produto: str,
    preco_unitario: float
):

    produto = ProdutoService.criar_produto(
        nome_produto,
        preco_unitario
    )

    return {
        "id_produto": produto.id_produto,
        "nome_produto": produto.nome_produto,
        "preco_unitario": produto.preco_unitario
    }

@app.get("/pedidos")
def listar_pedidos(
    canal_pedido: CanalPedido | None = None
):
    if canal_pedido:

        pedidos = PedidoService.listar_por_canal(
            canal_pedido.value
        )

    else:

        pedidos = PedidoService.listar_pedidos()

    return [
        {
            "id_pedido": p.id_pedido,
            "id_cliente": p.id_cliente,
            "data_pedido": p.data_pedido,
            "status": p.status,
            "canal_pedido": p.canal_pedido,
            "valor_total": p.valor_total
        }
        for p in pedidos
    ]

@app.post("/pedidos", status_code=status.HTTP_201_CREATED)
def criar_pedido(
    id_cliente: int,
    canal_pedido: CanalPedido
):

    pedido = CriarPedidoService.criar_pedido(
        id_cliente,
        "29/06/2026",
        canal_pedido.value,
        0
    )

    return {
        "id_pedido": pedido.id_pedido,
        "id_cliente": pedido.id_cliente,
        "canal_pedido": pedido.canal_pedido
    }

@app.get("/pedido_produto")
def listar_pedido_produto():

    itens = PedidoProdutoService.listar_pedido_produto()

    return [
        {
            "id_pedido_produto": p.id_pedido_produto,
            "id_produto": p.id_produto,
            "id_pedido": p.id_pedido,
            "quantidade": p.quantidade,
            "preco_unitario": p.preco_unitario
        }
        for p in itens
    ]
@app.put("/pedidos/{id}/status")
def atualizar_status(
        id_pedido: int,
        novo_status: StatusPedido
):

    pedido = AtualizarStatusPedidoService.atualizar_status(
        id_pedido,
        novo_status.value
    )

    if pedido is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Status inválido."
        )

    return {
        "id_pedido": pedido.id_pedido,
        "status": pedido.status
    }


@app.post("/pedido_produto",status_code=status.HTTP_201_CREATED)
def adicionar_produto_ao_pedido(
        id_produto: int,
        id_pedido: int,
        quantidade: int,
        preco_unitario: float
):

    item = PedidoProdutoService.adicionar_produto(
        id_produto,
        id_pedido,
        quantidade,
        preco_unitario
    )

    if item == "PRODUTO_NAO_ENCONTRADO":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado no estoque."
        )

    if item == "ESTOQUE_INSUFICIENTE":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Estoque insuficiente."
        )

    if item == "PEDIDO_PAGO":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Não é possível alterar um pedido já pago."
        )

    if item == "PEDIDO_NAO_ENCONTRADO":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pedido não encontrado."
        )
    return {
        "id_pedido_produto": item.id_pedido_produto,
        "id_produto": item.id_produto,
        "id_pedido": item.id_pedido,
        "quantidade": item.quantidade,
        "preco_unitario": item.preco_unitario
    }


@app.get("/estoque")
def listar_estoque():
    estoque = EstoqueService.listar_estoque()

    return [
        {
            "id_estoque": e.id_estoque,
            "id_loja": e.id_loja
        }
        for e in estoque
    ]

@app.post("/estoque", status_code=status.HTTP_201_CREATED)
def criar_estoque(id_loja: int):

    estoque = EstoqueService.criar_estoque(id_loja)

    return {
        "id_estoque": estoque.id_estoque,
        "id_loja": estoque.id_loja
    }

@app.get("/item_estoque")
def listar_item_estoque():
    estoque = ItemEstoqueService.listar_item_estoque()

    return [
        {
            "id_item_estoque": e.id_item_estoque,
            "id_estoque": e.id_estoque,
            "id_produto": e.id_produto,
            "quantidade": e.quantidade,
        }
        for e in estoque
    ]
@app.post("/item_estoque",status_code=status.HTTP_201_CREATED)
def adicionar_item_estoque(
        id_usuario: int,
        id_estoque: int,
        id_produto: int,
        quantidade: int
):
    usuario = UsuarioService.buscar_por_id(id_usuario)

    if usuario is None:
        raise HTTPException(
            status_code=404,
            detail="Usuário não encontrado."
        )

    if usuario.tipo_usuario != "Funcionario":
        raise HTTPException(
            status_code=403,
            detail="Somente funcionários podem alterar o estoque."
        )

    item = ItemEstoqueService.adicionar_item_estoque(
        id_estoque,
        id_produto,
        quantidade
    )

    return {
        #"id_estoque": item.id_estoque,
        "id_produto": item.id_produto,
        "quantidade": item.quantidade
    }
@app.get("/loja")
def listar_lojas():

    lojas = LojaService.listar_lojas()

    return lojas


@app.post("/loja")
def criar_loja(
        endereco: str,
        nome_unidade: str
):

    loja = LojaService.criar_loja(
        endereco,
        nome_unidade
    )

    return {
        "mensagem": "Loja cadastrada com sucesso.",
        "loja": loja
    }
@app.get("/cardapio")
def listar_cardapio(id_loja: int | None = None):

    if id_loja:
        cardapio = CardapioService.listar_por_loja(id_loja)
    else:
        cardapio = CardapioService.listar_cardapio()

    return [
        {
            "id_cardapio": i.id_cardapio,
            "id_loja": i.id_loja,
            "nome_cardapio": i.nome_cardapio
        }
        for i in cardapio
    ]

@app.post("/cardapio")
def criar_cardapio(
        id_loja: int,
        nome_cardapio: str
):

    cardapio = CardapioService.criar_cardapio(
        id_loja,
        nome_cardapio
    )

    return {
        "mensagem": "Cardápio cadastrado com sucesso.",
        "cardapio": cardapio
    }

@app.get("/cardapio_produto")
def listar_cardapio_produto(id_cardapio: int | None = None):

    if id_cardapio:
        cardapio_produto = CardapioProdutoService.listar_por_cardapio(id_cardapio)
    else:
        cardapio_produto = CardapioProdutoService.listar_cardapio_produto()

    return [
        {
            "id_cardapio_produto": i.id_cardapio_produto,
            "id_cardapio": i.id_cardapio,
            "id_produto": i.id_produto
        }
        for i in cardapio_produto
    ]

@app.post("/cardapio_produto")
def criar_cardapio_produto(
        id_cardapio: int,
        id_produto: int
):

    item = CardapioProdutoService.criar_cardapio_produto(
        id_cardapio,
        id_produto
    )

    return {
        "mensagem": "Produto adicionado ao cardápio.",
        "cardapio_produto": item
    }
@app.post("/pagamento", status_code=status.HTTP_200_OK)

def realizar_pagamento(
        id_pedido: int,
        forma_pagamento: str,
        valor: float
):
    resultado = PagamentoService.realizar_pagamento(
        id_pedido,
        forma_pagamento,
        valor
    )
    if resultado == "PEDIDO_NAO_ENCONTRADO":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pedido não encontrado."
        )
    if resultado == "PEDIDO_SEM_PRODUTOS":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="O pedido não possui produtos."
        )
    if resultado == "PEDIDO_PAGO":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Este pedido já foi pago."
        )
    if resultado == "PAGAMENTO_RECUSADO":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Pagamento recusado."
        )

    return resultado

@app.get("/pagamentos")
def listar_pagamentos():
    pagamentos = PagamentoService.listar_pagamentos()

    return [
        {
            "id_pagamento": p.id_pagamento,
            "id_pedido": p.id_pedido,
            "status": p.status,
            "forma_pagamento": p.forma_pagamento,
            "valor": p.valor
        }
        for p in pagamentos
    ]
