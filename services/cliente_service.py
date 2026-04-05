from repositories.cliente_repository import ClienteRepository
from models.enums import StatusCliente
from datetime import datetime


class ClienteService:
    def __init__(self):
        self.repo = ClienteRepository()

    # 🔹 RF01 – Cadastrar cliente
    def cadastrar_cliente(self, id, nome, telefone, email):
        cliente = {
            "id": id,
            "nome": nome,
            "telefone": telefone,
            "email": email,
            "status": StatusCliente.ATIVO.value,
            "pagamentos": []
        }

        self.repo.salvar_cliente(cliente)
        return cliente

    # 🔹 Listar clientes
    def listar_clientes(self):
        return self.repo.listar_clientes()

    # 🔹 Buscar cliente por ID
    def buscar_cliente(self, id):
        clientes = self.repo.listar_clientes()
        for c in clientes:
            if c["id"] == id:
                return c
        return None
    


    
def registrar_pagamento(self, cliente_id, valor, mes_referencia, metodo):
    clientes = self.repo.listar_clientes()

    for cliente in clientes:
        if cliente["id"] == cliente_id:

            # 🔒 RN01 – não permitir pagamento duplicado no mês
            for p in cliente["pagamentos"]:
                if p["mes_referencia"] == mes_referencia:
                    raise ValueError("Pagamento já registrado para este mês")

            pagamento = {
                "valor": valor,
                "data": datetime.now().strftime("%d/%m/%Y"),
                "mes_referencia": mes_referencia,
                "metodo_pagamento": metodo
            }

            cliente["pagamentos"].append(pagamento)

            self.repo._save({"clientes": clientes})
            return pagamento

    raise ValueError("Cliente não encontrado")



def verificar_inadimplencia(self):
    clientes = self.repo.listar_clientes()
    mes_atual = datetime.now().strftime("%m/%Y")

    for cliente in clientes:
        pagou = any(p["mes_referencia"] == mes_atual for p in cliente["pagamentos"])

        if not pagou:
            cliente["status"] = StatusCliente.INADIMPLENTE.value

    self.repo._save({"clientes": clientes})



def cancelar_inadimplentes(self):
    clientes = self.repo.listar_clientes()

    for cliente in clientes:
        if len(cliente["pagamentos"]) < 2:
            continue

        ultimos = cliente["pagamentos"][-2:]

        # lógica simplificada (vamos melhorar depois)
        if all(p is None for p in ultimos):
            cliente["status"] = StatusCliente.CANCELADO.value

    self.repo._save({"clientes": clientes})



