import random

def menu():
    while True:
        escolha = int(input("\nSeja bem Vindo ao Mastermind!\n(1) Regras do Jogo\n(2) Jogar\nDigite: "))

        match escolha:
            case 1:
                regras()
            case 2:
                jogo()
            case _:
                print("Digite 1 ou 2")


def jogo():
    senha = gerar_senha()
    tentativas = 10

    print("Tente adivinhar a senha de 4 números (entre 1 e 6).")

    for tentativa in range(1, tentativas + 1):
        while True:
            palpite = input(f"\nTentativa {tentativa}: ")
            if jogador_numero(palpite):
                break
            else:
                print("Digite 4 números entre 1 e 6.")

        pretos, brancos = verificar_pinos(senha, palpite)

        print(f"⚫ Pinos Pretos: {pretos}")
        print(f"⚪ Pinos Brancos: {brancos}")

        if pretos == 4:
            print(" Você ganhou!")
            print("A senha era:", ''.join(map(str, senha)))
            return

    print("Você perdeu! A senha era:", ''.join(map(str, senha)))


def regras():
    print("O objetivo do jogo é adivinhar uma senha secreta composta por 4 números entre 1 e 6, gerada aleatoriamente pelo sistema. Os números podem se repetir. A cada rodada, você deve digitar um palpite com exatamente 4 números. Após cada tentativa, você receberá um feedback: os pinos pretos indicam quantos números você acertou na posição correta, enquanto os pinos brancos indicam quantos números estão corretos, mas na posição errada. Você tem até 10 tentativas para descobrir a senha. Se acertar os 4 números na posição correta, você vence o jogo. Caso não consiga após as 10 tentativas, você perde. Boa sorte!")

    while True:
        sair = int(input("Aperte 1 para voltar ao menu: "))
        if sair == 1:
            return
        else:
            print("Valor inválido!")


def gerar_senha():
    return [random.randint(1, 6) for _ in range(4)]


def jogador_numero(numero):
    if len(numero) != 4:
        return False
    if not numero.isdigit():
        return False
    for num in numero:
        if int(num) < 1 or int(num) > 6:
            return False
    return True


def verificar_pinos(senha, numero):
    palpite = [int(x) for x in numero]

    pretos = 0
    brancos = 0

    freq_senha = [0] * 7

    
    freq_palpite = [0] * 7


    for i in range(4):
        if palpite[i] == senha[i]:
            pretos += 1
        else:
            freq_senha[senha[i]] += 1
            freq_palpite[palpite[i]] += 1


    for i in range(1, 7):
        brancos += min(freq_senha[i], freq_palpite[i])

    return pretos, brancos


menu()