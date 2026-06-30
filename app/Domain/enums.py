from enum import Enum


class CanalPedido(str, Enum):
    APP = "APP"
    TOTEM = "TOTEM"
    BALCAO = "BALCAO"
    PICKUP = "PICKUP"
    WEB = "WEB"

class StatusPedido(str, Enum):
    EM_ANDAMENTO = "Em andamento"
    PAGO = "Pago"
    CANCELADO = "Cancelado"
    AGUARDANDO_PAGAMENTO = "Aguardando pagamento"
    APROVADO = "Aprovado"

class TipoUsuario(str, Enum):
    FUNCIONARIO = "Funcionario"
    CLIENTE = "Cliente"
    GERENTE = "Gerente"