from random import randint


vitoria = 0
msg = 'PARABÉNS, VOCÊ GANHOU E PODERÁ JOGAR NOVAMENTE!\n'
print('\033[1;42mBEM-VINDO AO PROGRAMA DE PAR OU ÍMPAR.\033[m\n')

while True:
    computador = randint(1, 10)
    num = int(input('Escolha um numero: '))
    pi = str(input('PAR ou ÍMPAR? ')).upper()[0].strip()
    soma = computador + num
    print(f'Computador escolheu {computador} e você {num} que da = {soma} ')

    if pi in 'P' and soma % 2 == 0:
        vitoria += 1
        print(f'\033[34m{msg}\033[m')
    elif pi in 'I' and soma %2 != 0:
        vitoria += 1
        print(f'\033[34m{msg}\033[m')
    else:
        break