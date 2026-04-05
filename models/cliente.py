from typing import List
from models.enums import StatusCliente
from models.pagamento import Pagamento


class Cliente:
    def __init__(self, id: int, nome: str, telefone: str, email: str):
        self.id = id
        self.nome = nome
        self.telefone = telefone
        self.email = email
        self.status = StatusCliente.ATIVO
        self.pagamentos: List[Pagamento] = []