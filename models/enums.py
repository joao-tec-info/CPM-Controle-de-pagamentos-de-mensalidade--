from enum import Enum

class StatusCliente(Enum):
    ATIVO = "ATIVO"
    INADIMPLENTE = "INADIMPLENTE"
    CANCELADO = "CANCELADO"


class MetodoPagamento(Enum):
    PIX = "PIX"
    CARTAO = "CARTAO"
    DINHEIRO = "DINHEIRO"
    OUTRO = "OUTRO"

