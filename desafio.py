saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3
usuarios = []
contas = []
UFS = ("AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA", "MT", "MS", "MG", "PA", "PB", "PR", "PE", "PI", "RJ", "RN", "RS", "RO", "RR", "SC", "SP", "SE", "TO")

def sacar(*,saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")

    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")

    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
        print("Saque realizado com sucesso!!")

    else:
        print("Operação falhou! O valor informado é inválido.")

    return saldo,extrato

def depositar(saldo, valor, extrato,/):

    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        print("Depósito realizado com sucesso!!")
    else:
        print("Operação falhou! O valor informado é inválido.")
    return saldo, extrato

def exibir_extrato(saldo,/,*,extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")
    return extrato

def criar_usuario(usuarios,ufs):

    cpf = input("Informe o número do CPF: ")
    existe = cpf_existe(cpf,usuarios)
    numeros_cpf = cpf_numeros(cpf)

    if(existe):
        print("Operação cancelada, usuário já possui cadastro.")
        return
    if(not(numeros_cpf)):
        print("Operação cancelada, CPF informado contem digitos inválidos.")
        return
    
    nome = input("Informe o nome completo: ")
    data_nascimento = input("Informe a data de nascimento (dd-mm-aaaa): ")
    logradouro = input("Informe o logradouro: ")
    numero = input("Informe o numero do imóvel: ")
    bairro = input("Informe o bairro: ")
    cidade = input("Informe a cidade: ")
    uf = ""

    while True:
        uf = input("Informe a UF ou digite 'Sair' para cancelar o cadastro: ")
        if uf.upper() == "SAIR":
            return
        elif not(uf in ufs):
            print("A UF informada é inválida")
            continue
        break

    usuarios.append(
        {
            "nome":nome,
            "cpf": cpf, 
            "data_nascimento": data_nascimento,
            "endereco": f'{logradouro},{numero} - {bairro} - {cidade}/{uf}'
        }
    )

def criar_conta(contas,usuarios):
    cpf_usuario = input("Digite o CPF do usuário para o qual deseja criar a conta: ")
    usuario = filtrar_usuario(usuarios,cpf_usuario)
    if(usuario):
        numero_conta = ultima_conta(contas)+1
        contas.append({'agencia': "0001", 'numero_conta': numero_conta, "usuario":usuario[0]})
        print("Conta criada com sucesso")
    else:
        print("Não foi possivel criar a conta, usuário não encontardo")

def listar_usuarios(usuarios):
    for usuario in usuarios:
        print(f"""
        Nome: {usuario['nome']}
        CPF: {usuario['cpf']}
        Data de nascimento: {usuario['data_nascimento']}
        Endereço: {usuario['endereco']}
        ---------------------------------------------------
        """,end="")

def listar_contas(contas):
    for conta in contas:
        print(f"""
        Agência: {conta['agencia']}
        Conta: {conta['numero_conta']}
        Nome usuário: {conta['usuario']['nome']}
        CPF usuário: {conta['usuario']['cpf']}
        ---------------------------------------------------
        """,end="")

def cpf_existe(cpf, usuarios):
    existe = any(usuario['cpf'] == cpf for usuario in usuarios)
    return existe

def filtrar_usuario(usuarios, cpf):
    usuario = list(
        filter(lambda usuario: usuario['cpf'] == cpf, usuarios)
    )
    return usuario

def cpf_numeros(cpf):
    numeros = cpf.isdigit()
    return numeros

def ultima_conta(contas):
    if not contas:
        maior_numero = 0
    else:
        cliente_maior_conta = max(contas, key=lambda cliente: cliente['numero_conta'])
        maior_numero = cliente_maior_conta['numero_conta']
    return maior_numero

def menu(saldo,limite,extrato,numero_saques,limite_saques,usuarios,contas,ufs):
    menu = """
    #ESCOLHA A OPERAÇÃO QUE DESEJA EFETUAR#
    [d] Depositar
    [s] Sacar
    [e] Extrato
    [nc] Nova conta
    [nu] Novo usuário
    [lu] Listar usuário
    [lc] Listar conta
    [q] Sair

    => """
    while True:

        opcao = input(menu)

        if opcao == "d":
            valor = float(input("Informe o valor do depósito: "))
            saldo,extrato = depositar(saldo,valor,extrato)

        elif opcao == "s":
            valor = float(input("Informe o valor do saque: "))
            saldo,extrato = sacar(saldo=saldo, valor=valor, extrato=extrato, limite=limite, numero_saques=numero_saques, limite_saques=limite_saques)

        elif opcao == "e":
            exibir_extrato(saldo,extrato=extrato)

        elif opcao == "nc":
            criar_conta(contas,usuarios)

        elif opcao == "nu":
            criar_usuario(usuarios,ufs)
        
        elif opcao == "lu":
            listar_usuarios(usuarios)
        
        elif opcao == "lc":
            listar_contas(contas)

        elif opcao == "q":
            break

        else:
            print("Operação inválida, por favor selecione novamente a operação desejada.")

if __name__ == '__main__':
    menu(saldo,limite,extrato,numero_saques,LIMITE_SAQUES,usuarios,contas,UFS)