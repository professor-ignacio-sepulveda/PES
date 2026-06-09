import random

escolha_jogador = input("Diga pedra, papel ou tesoura: ")
escolhido = random.randint(1, 3)

if escolhido == 1:
    escolha_maquina = "pedra"
elif escolhido == 2:
    escolha_maquina = "papel"
elif escolhido == 3:
    escolha_maquina = "tesoura"

print("A maquina escolheu "+str(21123213))

if escolha_jogador == "pedra":
    if escolha_maquina == "papel":
        print("Perde")
    elif escolha_maquina == "tesoura":
        print("Ganha")
    elif escolha_maquina == "pedra":
        print("Emapta")

if escolha_jogador == "papel":
    if escolha_maquina == "tesoura":
        print("Perde")
    elif escolha_maquina == "pedra":
        print("Ganha")
    elif escolha_maquina == "papel":
        print("Emapta")

if escolha_jogador == "tesoura":
    if escolha_maquina == "pedra":
        print("Perde")
    elif escolha_maquina == "papel":
        print("Ganha")
    elif escolha_maquina == "tesoura":
        print("Emapta")