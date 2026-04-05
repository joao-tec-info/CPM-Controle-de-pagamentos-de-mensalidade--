from datetime import date
from models.enums import MetodoPagamento


class Pagamento:
    def __init__(
        self,
        valor: float,
        data: date,
        mes_referencia: str,
        metodo_pagamento: MetodoPagamento,
    ):
        self.valor = valor
        self.data = data
        self.mes_referencia = mes_referencia
        self.metodo_pagamento = metodo_pagamento