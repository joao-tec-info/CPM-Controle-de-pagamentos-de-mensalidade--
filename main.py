from services.cliente_service import ClienteService

service = ClienteService()

while True:
    print("\n1 - Cadastrar cliente")
    print("2 - Listar clientes")
    print("3 - Registrar pagamento")
    print("0 - Sair")

    op = input("Escolha: ")

    if op == "1":
        id = int(input("ID: "))
        nome = input("Nome: ")
        telefone = input("Telefone: ")
        email = input("Email: ")

        try:
            service.cadastrar_cliente(id, nome, telefone, email)
            print("Cliente cadastrado com sucesso!")
        except Exception as e:
            print("Erro:", e)

    elif op == "2":
        clientes = service.listar_clientes()
        for c in clientes:
            print(c)

    elif op == "3":
        id = int(input("ID do cliente: "))
        valor = float(input("Valor: "))
        mes = input("Mês (MM/AAAA): ")
        metodo = input("Método (PIX/CARTAO/DINHEIRO): ")

        try:
            service.registrar_pagamento(id, valor, mes, metodo)
            print("Pagamento registrado!")
        except Exception as e:
            print("Erro:", e)

    elif op == "0":
        break