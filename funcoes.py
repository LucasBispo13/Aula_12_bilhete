def cadastro_usuario():
    nome = input("Digite o seu nome completo:\n")
    cpf = input("Digite o seu CPF (Apenas Números):\n")
        
    if len(cpf) != 11:
        print("O seu CPF está incorreto! Retorne e tente novamente")
        return "CPF-Invalido"
    else:
        bilhete = {
            "nome": nome,
            "cpf": cpf,
            "saldo" : 0,
            "extrato": []
        }
    return bilhete

def menu_opicoes():
    print("_-_-_-_-_-_-_-_-Menu de Opções-_-_-_-_-_-_-_\n\n")
    print("1 - Recarregar bilhete")
    print("2 - Passar na catraca")
    print("3 - Ver saldo")
    print("4 - Ver extrato")
    print("5 - Encerrar sistemar")

def recarregar(bilhete):
    valor = input("Digite o valor a creditar: R$ ")

    if not valor.isdigit():
        print("valor inválido! Digite apenas números inteiros")
        return
    
    valor_float = float(valor)
    
    if valor_float <= 0: 
        print("Valor a ser recarregado deve ser maior que R$ 0")
        return

    bilhete["saldo"] += valor_float
    bilhete["extrato"].append(f"Creditado R${valor_float}")
    print("recarga feita com sucesso!!")

def verificar_saldo(bilhete):
    print(f"Saldo atual R$ {bilhete["saldo"]}")

def catraca(bilhete):
    passagem = input("Quantas vezes passou na catraca?")
    valor_passagem = 4.40
    if not passagem.isdigit():
        print("valor inválido! Digite apenas números inteiros")
        return

    passagem_int = int(passagem)
    passagem_realizada = passagem_int * valor_passagem 
    
    if passagem_realizada <= 0 or passagem_realizada >  bilhete["saldo"] / passagem_int:
        print("Valor invalido!!")
        return
          
    bilhete["saldo"] - (passagem_int * valor_passagem)
    bilhete["extrato"].append(f"Debitado R${passagem_int * valor_passagem}")

def mostra_extrato(bilhete):
    if len(bilhete["extrato"]) <= 0:
        print("Nenhuma movimentação registrada.")
    else:
        for registro in bilhete["extrato"]:
            print(registro)
