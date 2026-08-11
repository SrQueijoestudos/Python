Notas = [0,0,0,0,0]
soma = 0 
print("=========== Média Escolar ===========")
QtdNotas = int(input("Informe a quantidade de notas que irá lançar: (Máximo 5)"))
if QtdNotas <=5:
    for i in range(QtdNotas):
        Notas[i] = float(input("Digite a nota: "))
        soma = soma +Notas[i]

    print("Calculando média final...")
    for i in range(QtdNotas):
        print("Nota ", i+1, ": ", Notas[i])
    print("Cálculo das notas: ", soma)
    MédiaFinal = soma/QtdNotas
    print("Média final: ", MédiaFinal)
    if MédiaFinal >=6.5:
        print("Você está acima da média (6.5)")
        print("Você passou de ano!")
    elif MédiaFinal > 4 and MédiaFinal < 6.4:
        print("Você quase passou de ano!")
        print("Você provavelmente irá passar no exame final! \n Boa sorte!")
    else:
        print("Você reprovou de ano!")
else:
    print("A quantidade digitada excede a quantidade máxima de notas disponíveis!")