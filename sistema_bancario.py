def menu ():
    menu = """

    [1]Novo usuário
    [2]Nova conta
    [3]Depositar
    [4]Sacar
    [5]Extrato
    [0]Sair

    """
    return int(input(menu))


def depositar(saldo, valor, extrato,/):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        print("Deposito realizado com sucesso")

    else:
        print("Operação falhou! O valor informado é inválido.")

    return saldo, extrato


def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print("Operação falhou! Saldo insuficiente")

    elif excedeu_limite:
        print("Operação falhou! Valor ultrapassa o limite permitido para saque")

    elif excedeu_saques:
        print("Operação falhou! Você ultrapassou o limite de saques diarios permitido")
            
    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques +=1
        print("Saque realizado com sucesso!")
        
    else:
        print("Operação inválida! O valor informado é invalido")

    return saldo, extrato, numero_saques


def exibir_extrato(saldo, /, *, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")


def cadastrar_usuario(usuarios):
    cpf = input("Digite seu cpf, apenas os números: ")
    usuario = verificar_cpf(cpf, usuarios)

    if usuario:
        print("já existe um usuario com esse CPF")
        return

    nome = input("Informe seu nome completo: ")
    data_nascimento = input("Informe sua data de nascimento: dd/mm/aaaa: ")
    endereco = input("Informe seu endereço: ")
    
    usuarios.append({"nome":nome, "data_nascimento":data_nascimento, "cpf": cpf, "endereco":endereco})
    print("\nUsuario cadastrado com sucesso !")


def cadastrar_conta_bancaria(agencia, numero_conta, usuarios):
    cpf = input("Digite seu cpf: ")
    usuario = verificar_cpf(cpf, usuarios)

    if usuario:
        print("Usuario cadastrado com sucesso")
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario":usuario}

    else: 
        print("Usuario não encontrado! Faça o cadastro antes de criar a conta")

def verificar_cpf(cpf, usuarios):
    cpf_verificado = [usuario for usuario in usuarios if usuario["cpf"] == cpf]
    return cpf_verificado[0] if cpf_verificado else None

def main ():
    LIMITE_SAQUES = 3
    AGENCIA = "0001"

    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    usuarios = []
    contas = []

    while True:
        opcao = menu()

        if opcao == 1:
            cadastrar_usuario(usuarios)

        elif opcao == 2:
            numero_conta = len(contas) + 1
            conta = cadastrar_conta_bancaria(AGENCIA, numero_conta, usuarios)

            if contas:
                contas.append(conta)

        elif opcao == 3:

            valor = float(input("Informe o valor do depósito: "))
            saldo, extrato = depositar(saldo, valor, extrato)

        elif opcao == 4:

            valor = float(input("Informe o valor do saque: "))
            saldo,extrato, numero_saques = sacar(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=LIMITE_SAQUES,
            )
            
        elif opcao == 5:
            
            exibir_extrato(saldo, extrato=extrato)

        elif opcao == 0:
            break

        else:
            print("Operação falhou, informe novamente a operação desejada")

main()