op = -1
nomeCadastrado = ""
idadeCadastrada = 0
emailCadastrado = ""
senhaCadastrada = ""
while op != 0:
    print("0-Sair")
    print("1- Cadastrar")
    print("2- Login")
    op = int(input("Digite a opção desejada:"))

    if op == 0:
        print("Saindo do programa...") 
    if op == 1:
        nomeCadastrado = input("Digite seu nome:")
        idadeCadastrada = int(input("Digite sua idade:"))
        emailCadastrado = input("Digite seu email:")
        senhaCadastrada = input("Digite sua senha:")
        if nomeCadastrado == "" or idadeCadastrada == 0 or emailCadastrado == "" or senhaCadastrada == "":
            print("Todos os campos devem ser preenchidos!")
        else:
            print("Cadastro realizado com sucesso!")
    elif op == 2:
        emailLogin = input("Digite seu email:")
        senhaLogin = input("Digite sua senha:")
        if emailLogin == emailCadastrado and senhaLogin == senhaCadastrada:
            print("Login realizado com sucesso!")
            break
        elif emailLogin == "" or senhaLogin == "":
            print("Email ou senha não podem ser vazios!")
        elif emailCadastrado == "" and senhaCadastrada == "":
            print("Nenhum cadastro foi realizado!")
        else:
            print("Email ou senha incorretos!")