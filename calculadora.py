import math


# Vou fazer uma calculadora totalmente do zero e com tudo que aprendi até agora.

#função menu, para apresentar as opções da calculadora.
def menu():
    print("""Bem vindo a calculadora!
        Para cada número será feito uma operação.
                        Menu
                    1 - Soma.
                    2 - Subtração.
                    3 - Divisão.
                    4 - Multiplicação.
                    5 - Potencia.
                    6 - Raiz quadrada.
                    7 - Porcetagem.
                    0 - Para sair.
            """)

#Função para fazer a soma

def somar(numeros):
    print(f"Sua soma dos número é: {sum(numeros)}")

#Fução para fazer a subtração

def subtracao(numeros):
    resultado = numeros[0]
    for numero in numeros[1:]:
        resultado = resultado - numero
    print(f"Sua subtração deu: {resultado}")    

#função para fazer a Divisão

def divisao(numeros):
    resultado = numeros[0]
    for numero in numeros[1:]:
        if numero == 0:
            print(f"Não pode dividir por zero")
            return
        else:
            resultado = resultado / numero
    print(f"Sua Divisão deu: {resultado}")        

#função multiplicação

def mult(numeros):
    resultado = numeros[0]
    for numero in numeros[1:]:
        resultado = resultado * numero

    print(f"Sua multiplicação é: {resultado}")    
    
#Função da potencia
def potencia(numero1, numero2):
        resultado = math.pow(numero1,numero2)
        print(f"Sua Valor em potência é: {resultado}")

#função para raiz quadrada

def raiz(numero):
    resultado = math.sqrt(numero)
    print(f"A raiz quadrada é: {resultado}")

#função para Porcetagem

def porcetagem(porcetagem, valor):
    resultado = (porcetagem/100) * valor
    print(f"A sua porcetagem e: {resultado}")

while True:
    menu()
    decisao = int(input("Selecione o calculo que deseja fazer:"))
    if decisao == 1:
        numeros_para_soma = []
        continuar = ""
        while True:
            soma = float(input("Digite os valores que deseja somar:"))
            numeros_para_soma.append(soma)
            print("Número adicionado!")
            if len(numeros_para_soma)>= 2:
                print(f"Você tem: {len(numeros_para_soma)} para somar")
                continuar = input("Você deseja continuar? (s/n)").lower()
                if continuar == 's':
                    continue 
                else:
                    somar(numeros_para_soma)
                    break
    elif decisao == 2:
        numeros_para_subtrair = [] 
        continuar = ""
        while True:
            menos = float(input("Digite os valores que deseja subtrair:"))
            numeros_para_subtrair.append(menos)
            print("Número adicionado!")
            if len(numeros_para_subtrair)>= 2:
                print(f"Você tem: {len(numeros_para_subtrair)} para subtrair")
                continuar = input("Você deseja continuar? (s/n)").lower()
                if continuar == 's':
                    continue 
                else:
                    subtracao(numeros_para_subtrair)
                    break
    elif decisao == 3:
        numeros_para_divisao = [] 
        continuar = ""
        while True:
            dividir = float(input("Digite os valores que deseja dividir:"))
            numeros_para_divisao.append(dividir)
            print("Número adicionado!")
            if len(numeros_para_divisao)>= 2:
                print(f"Você tem: {len(numeros_para_divisao)} para dividir")
                continuar = input("Você deseja continuar? (s/n)").lower()
                if continuar == 's':
                    continue 
                else:
                    divisao(numeros_para_divisao)
                    break
    elif decisao == 4:
        numeros_para_mult = []
        continuar = ""
        while True:
            multi = float(input("Digite os valores que deseja multiplicar:"))
            numeros_para_mult.append(multi)
            print("Número adicionado!")
            if len(numeros_para_mult) >= 2:
                print(f"Você tem: {len(numeros_para_mult)} para multiplicar")
                continuar = input("Você deseja continuar? (s/n)").lower()
                if continuar == "s":
                    continue
                else:
                    mult(numeros_para_mult)
                    break
    elif decisao == 5:
        base = int(input("Digite a sua base:"))
        potencias = int(input("Digite a sua potencia:"))
        potencia(base,potencias)
    elif decisao == 6:
        numero_para_raiz = int(input("Digite o número que para raiz:"))
        raiz(numero_para_raiz)
    elif decisao == 7:
        numero_para_porcetagem = float(input("Digite a sua porcetagem:"))
        numero = float(input("Digite o numero que voce quer descobir:"))
        porcetagem(numero_para_porcetagem,numero)
    elif decisao == 0:
        print("calculadora encerrando!")
        print("Obrigado por utilizar!!")
        break

           
         
