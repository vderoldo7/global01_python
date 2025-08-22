import os
#foram reutilizadas as duas funções isint e isfloat do cp3 para ajudar nas condições das funções
def isint(s: str) -> bool: 
    digito = "0123456789" 
    valido = True  
    if s[0] in "+-" or s[0] in digito: 
        for i in range (1, len(s)): 
            if s[i] not in digito: 
                valido = False  
                break 
    else: 
        valido = False 
    return valido  

def isfloat(v: str) -> bool: 
    if v[0] == '-' or v[0] == '+': 
        v = v.replace('-','',1) 
    v = v.replace('.','',1) 
    return v.isdigit()
#essa função exibe no programa principal para fazer um cadastro de quem quer ajudar
def cadastro_ajuda() -> list:
    l=[]
    print("Efetue o cadastro para sua ajuda/doação: ")
    while True:
        l.insert(0,input("Digite seu nome(apenas com letras): "))
        if isfloat(l[0]) or isint(l[0]):
            print("DIGITE SEU NOME COM LETRAS!")
            continue
        else:
            break
    l.insert(1,input("DIgite seu e-mail: "))
    while True:
        l.insert(2,input("Digite seu telefone(apenas com números): "))
        if not isint(l[2]) or not isfloat(l[2]):
            print("DIGITE SEU TELEFONE COM NUMEROS!")
            continue
        else:
            break
    l.insert(3,input("O que você vai doar?: "))
    while True:
        l.insert(4,input("Qual sua preferência de contato? (Apenas E-mail ou Telefone(Do mesmo jeito escrito)): "))
        if l[4]!="E-mail" and l[4]!="Telefone":
                print("DIGITE OU E-mail OU Telefone!")
                continue
        else:
            break
    l.insert(5,input("Digite uma mensagem(Caso queira dar algum detalhe...): "))
    return l
#essa função exibe no programa principal um pequeno cadastro para quem quer relatar um acontecimento de um desastre natural
def relato() -> list:
    l=[]
    print("Gostaria de fazer um relato? \nFuncionalidades: \nRelatos de ocorrências com geolocalização \nMapeamento interativo em tempo real \nGestão inteligente de doações")
    relato=input("Quer relatar uma ocorrência? (Digite sim): ")
    if relato == "S" or relato == "s" or relato =="Sim" or relato == "sim":
        print("Relatar ocorrência: ")
        while True:
            l.insert(0,input("Seu nome(apenas com letras): "))
            if isfloat(l[0]) or isint(l[0]):
                print("Digite seu nome com letras")
                continue
            else:
                l.insert(1,input("Seu E-mail: "))
                l.insert(2,input("Local de ocorrência: "))
                l.insert(3,input("Descrição: "))
                break
    return l
#essa função exibe no programa principal um cadastro para quem precisa de ajuda
def cadastro_necessidade()->list:
    l1=[]
    print("Efetue o cadastro para receber ajuda: ")
    while True:
        l1.insert(0,input("Digite seu nome(apenas com letras): "))
        if isfloat(l1[0]) or isint(l1[0]):
            print("DIGITE SEU NOME COM LETRAS!")
            continue
        else:
            break
    l1.insert(1,input("DIgite seu e-mail: "))
    while True:
        l1.insert(2,input("Digite seu telefone(apenas com números): "))
        if not isint(l1[2]) or not isfloat(l1[2]):
            print("DIGITE SEU TELEFONE COM NUMEROS!")
            continue
        else:
            break
    l1.insert(3,input("O que você quer receber?: "))
    while True:
        l1.insert(4,input("Qual sua preferência de contato? (Apenas E-mail ou Telefone(Do mesmo jeito escrito)): "))
        if l1[4]!="E-mail" and l1[4]!="Telefone":
                print("DIGITE OU E-mail OU Telefone!")
                continue
        else:
            break
    l1.insert(5,input("Qual o motivo da necessidade?: "))
    return l1
    
    
    