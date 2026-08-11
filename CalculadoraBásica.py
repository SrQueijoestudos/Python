op = 10
while op != 0:
  print("0- Sair")
  print("1- Soma ")
  print("2- Subtração ")
  print("3- Multiplicação ")
  print("4- Divisão ")
  op = int(input("Escolha uma opção: "))
  if op == 0:
    print("Você escolheu sair do programa!!")
    break
  if op == 1:
      print("Você escolheu somar dois números!!")
      num1 = float(input("Informe o primeiro número: "))
      num2 = float(input("Informe o segundo número: "))
      print("Resultado da soma: ", num1+num2)

  elif op == 2: 
    print("Você escolheu subtrair dois números!!")
    num1 = float(input("Informe o primeiro número: "))
    num2 = float(input("Informe o segundo número: "))
    print("Resultado da subtração: ", num1-num2)

  elif op == 3: 
    print("Você escolheu multiplicar dois números!!")
    num1 = float(input("Informe o primeiro número: "))
    num2 = float(input("Informe o segundo número: "))
    print("Resultado da multiplicação: ", num1*num2)

  elif op == 4:
    print("Você escolheu dividir dois números!!")
    num1 = float(input("Informe o primeiro número: "))
    num2 = float(input("Informe o segundo número: "))
    print("Resultado da divisão: ", num1/num2)

  else: 
    print("Opção inválida!!")