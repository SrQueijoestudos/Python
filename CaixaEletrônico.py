op = -1
usuario = ""
senha = ""
saldo = 2550
opLogin = -1
while op != 0:
    print(" 0- Sair")
    print(" 1- Login")
    op = int(input("Digite a opção de sua escolha: "))
    match op:
        case 0:
            print("Até logo! \nSaindo do programa...")
        case 1:
            usuario = input("Informe o seu usuário: ")
            senha = input("Informe a sua senha: ")
            if usuario == "Lucas" and senha == "142059":
                usuario == ""
                senha == ""
                while opLogin != 0:
                    print("Bem vindo ao banco ", usuario, " !!")
                    print("Saldo disponível: ", saldo)
                    print("0- Sair")
                    print("1- Sacar")
                    print("2- Depositar")
                    opLogin = int(input("Escolha uma opção: "))
                    match opLogin:
                        case 0:
                            print("Voltando ao menu principal...")
                            break
                        case 1:
                            if saldo <=0:
                                print("Vai sacar oq aqui pae")
                                print("Um sabonete usado é menos liso q tu")
                            else:

                                print("Você escolheu sacar algum dinheiro na sua conta!! ")
                                QtdSacar = float(input("Informe a quantidade a ser sacada: "))
                                if QtdSacar > saldo:
                                    print("Quantidade inválida digitada!!")
                                    print("O valor digitado excede seu saldo disponível na conta!")
                                else: 
                                    print("Realizando saque...")
                                    saldo = saldo - QtdSacar
                                    print("Saque realizado com sucesso!!")
                        case 2:
                            print("Você esoclheu depositar algum dinheiro na sua conta!!")
                            QtdDeposito = float(input("Informe a quantia que irá depositar: "))
                            if QtdDeposito <0:
                                print("Quantidade indísponivel!")
                            else:
                                print("Depósito realizado com sucesso!!")
                                saldo = saldo + QtdDeposito
                                print("Realizando depósito...")
                                print("Depósito realizado com sucesso!")
                        case _:
                            print("Opção inválida!!")
        case _:
            print("Opção inválida!!")
