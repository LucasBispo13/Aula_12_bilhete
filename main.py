from funcoes import *

print("_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_\n\n")
print(" Você está no site de bilhete único TransParaty \n\n")
print("_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_ \n\n")

while True:
    conta_usuario = cadastro_usuario()

    if conta_usuario != "CPF-Invalido":
        print("Usuário cadastrado com sucesso! \n")

        while True:
                
            menu_opicoes()

            opcao_escolhida = input("Qual opção você deseja?")

            match opcao_escolhida:
                case "1":
                    recarregar(conta_usuario)
                case "2":
                    catraca(conta_usuario)
                case "3":
                    verificar_saldo(conta_usuario)
                case "4":
                    mostra_extrato(conta_usuario)
                case "5":
                    print("Encerrando sistema...")
                    break
        break


