saida = ''

def adicao(a, b):
    return a+b

def subtracao(a, b):
    return a-b

def multiplicacao(a, b):
    return a*b

def divisao(a, b):
    if b == 0:
        return 'Não foi possível realizar a divisão por 0'
    else:
        return a / b

def calculadora(a, b, operacao):
    if operacao == '+' or operacao == 'adicao':
        resultado = adicao(a, b)
    elif operacao == '-' or operacao == 'subtracao':
        resultado = subtracao(a, b)
    elif operacao == '*' or operacao == 'multiplicacao':
        resultado = multiplicacao(a, b)
    elif operacao == '/' or operacao == 'divisao':
        resultado = divisao(a, b)
    else:
        resultado = 'Operacao invalida: '+operacao
    return resultado

while saida.lower() != 'n':
    primeiro = input('Digite o primeiro número: ')
    segundo = input('Digite o segundo número: ')
    operacao = input('Digite a operaçâo: ')
    resultado = calculadora(int(primeiro), int(segundo), operacao)
    print('Resultado da operaçâo: '+str(resultado))
    saida = input('Deseja continuar? N para sair, qualquer outro texto para continuar ')
    