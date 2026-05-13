'''
Bem vindo ao ADIVINHATOR 2026 (jogo da adivinhação)
########################################***Regras***#################################################
- o jogo sorteia um valor entre 1-100
- o jogador a cada rodada tenta descobrir um número secreto.
- a cada tentativa o jogo da uma dica para o jogador.
- cada tentativa é computada.

ao descobrir o número secreto:
  - informar o total de tentativas
  - exibir o tempo que demorou para adivinhar.
  - mostrar quais foram os chutes errados
#####################################################################################################
'''

import time #biblioteca que trabalha com o tempo
import random #biblioteca que trabalha com aleatoriedade

#sorteia um numero inteiro entre 1 e 100
NUMERO_SECRETO = random.randint(1, 100)

print('Bem vindo ao ADIVINHATOR 2026')
print('Sorteando um número entre 1 e 100...')

#PARA A EXECUÇÃO DO PROGRAMA POR UM INTERVALO DE 3 SEGUNDOS
time.sleep(3)

print('*** Partida Iniciada ***')

#Captura o tempo do INICIO do programa
inicio = time.time()
while True:
    numero = int(input('Informe um numero [1-100]: '))
    if numero > NUMERO_SECRETO:
        print('O numero informado é MAIOR que o NUMERO_SECRETO')
    elif numero < NUMERO_SECRETO:
        print('O numero informado é menor que o NUMERO_SECRETO')
    else:
        print('*** Partida Finalizada ***')
        print()
        print('PARABENS!!! você descobriu o numero secreto.')
        break

input('Aperte ENTER para pausar...')

#Captura o tempo FINAL do programa
fim = time.time

print(f'Tempo decorrido: {int(fim-inicio)}')