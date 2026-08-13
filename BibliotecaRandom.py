# RESUMO RÁPIDO: 
# import rando as r: Inclusão de uma biblioteca de sorteio, nela há 4 tipos principais:
# (randint, choice, shuffle, uniform)
# randint: Igual ao u.sorteia() do portugol
# choice: Escolhe aleatóriamente um item dentro de um vetor, forma de usar: r.choice(nomeVetor)
# shuffle: Embaralha itens dentro de um vetor, forma de usar: r.shuffle(nomeVetor)
# uniform: Parecido com o randint, a principal diferença é que ele sorteia números REAIS 
# forma de usar: nomeVariavel = r.unifrom(0.0,5.0)
# print(f" O número sorteado foi: {nomeVariaverl:.xf}"), AQUI O :2.f DEIXA OS NÚMEROS ARRENDONDADOS COM x NÚMEROS DEPOIS NA VÍRGULA


# Parecido com a inclua biblioteca Util --> u
# Quase a mesma coisa, porém as funções da biblioteca são separadas, essa biblioteca (random) é a u.sorteia()
# O "as" é como que se fosse um "como", ou em outras palavras de é a "--> u"
import random as r
numeroSorteado = r.randint(0,5) 
# Esse f no print deixa o código e a informação juntas, sem criação de espaços automáticos, execute para ver a diferença
print(f" O número sorteado foi:{numeroSorteado}")
print(" O número sorteado foi:", numeroSorteado)

opcoes = ["pedra", "papel", "tesoura"]
# Aqui no r.choice ele escolhe um item aleátoria dentro do vetor opcoes
jogada_do_pc = r.choice(opcoes)

print(f"O computador escolheu: {jogada_do_pc}")

cartas = ["Ás", "Rei", "Dama", "Valete"]
# Aqui ele mistura o vetor Cartas, deixando-o de forma aleátoria
for i in range(3):
    r.shuffle(cartas) 
    print(f"{i+1}° sorteio: {cartas}")
print(f"Cartas embaralhadas: {cartas}")


# Sorteia um número quebrado entre 1.0 e 5.0
dinheiro_sorteado = r.uniform(1.0, 5.0)

# O .2f formata o número para ter apenas 2 casas decimais
print(f"Você ganhou R$ {dinheiro_sorteado:.2f}")