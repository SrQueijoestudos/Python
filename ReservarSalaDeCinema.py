salaNormal = [
    ["A1", "A2","A3","A4","A5"],
    ["B1", "B2","B3","B4","B5"],
    ["C1", "C2","C3","C4","C5"],
    ["D1", "D2","D3","D4","D5"],
    ["E1", "E2","E3","E4","E5"]
]
separacao = ["A", "B", "C", "D", "E"]
filmes = ["Interestelar",  "Carros", "Homem Aranha"]
print("===================== BEM VINDO AO POPCINE ======================================")
for i in range(3):
    print(i+1, " -", filmes[i])
op = int(input("Escolha uma opção: "))
match op:
    case 1:
        for i in range(5):
            print("\n" * 10)
            
        print("Você escolheu o filme: ", filmes[op-1])
        qtdIngresso = int(input("Informe a quantidade de pessoas que irão assistir o filme: "))

    case 2:
        for i in range(5):
                    print("\n" * 10)
        print("Você escolheu o filme: ", filmes[op-1])
        qtdIngresso = int(input("Informe a quantidade de pessoas que irão assistir o filme: "))

    case 3:
          for i in range(5):
            print("\n" * 10)
                              
            print("Você escolheu o filme: ", filmes[op-1])
            qtdIngresso = int(input("Informe a quantidade de pessoas que irão assistir o filme: "))

    case _:
          print("Opção inválida!!")
     
for k in range(qtdIngresso):
     for i in range(5):
        print("\n ",separacao[i], " -", end=" ")
        for j in range(5):
            print(salaNormal[i][j], end =" ")
     LugarSentado = input(("Informe onde a ", k+1,"° pessoa irá sentar: "))
     for l in range(5):
          for t in range(5):
               if LugarSentado == salaNormal[l][t]:
                    salaNormal[l][t] = "O"
               else:
                    print(" ")
