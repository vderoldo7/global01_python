import os
os.system("cls")

import bibliotecags as b


l=[]
l1=[]
r=[]
while True:
    #Pedir pro usuário escolher nossas funcionalidades
    print("Escolha uma opção: \n0 - Quero SAIR \n1 - Quero ajudar \n2 - Quero registrar um desastre natural \n3 - Quero me cadastrar (preciso de ajuda)")
    escolha = int(input("Escolha: "))
    match escolha:
        case 0:
            os.system("cls")
            print("Muito obrigado por usar nosso programa!")
            break
        case 1:
            os.system("cls")
            #guardando as variáveis em uma lista no programa principal, para reutilização dos dados de um cadastro de quem quer ajudar
            l=b.cadastro_ajuda()
            os.system("cls")
            #exibindo na tela as informações do login de quem quer ajudar
            print(f"Seu cadastros como doador/ajudante foi feito! Confira os dados abaixo: \nNome: {l[0]} \nE-mail: {l[1]} \nTelefone: {l[2]} \nSua Doação: {l[3]} \nPreferência de contato: {l[4]} \nSua mensagem: {l[5]} ")
    
        
        case 2:
            os.system("cls")
            #nessa escolha da casa 2, foi guardado o relato de um desastre natural em uma lista no programa principal
            r=b.relato()
            os.system("cls")
            #exibindo na tela as informações de quem relatou uma ocorrência de desastre natural
            print(f"Relato feito! \nNome: {r[0]} \nE-mail: {r[1]} \nLocal de ocorrência: {r[2]} \nDescrição: {r[3]}")
            
        case 3:
            os.system("cls")
            #guardando novamente as variáveis em uma lista no programa principal, porém é um cadastro de uma pessoa que precisa de ajuda
            l1=b.cadastro_necessidade()
            os.system("cls")
            #exibindo na tela as informações do login de quem precisa de ajuda
            print(f"Seu cadastros como receptor foi feito! Confira os dados abaixo: \nNome: {l1[0]} \nE-mail: {l1[1]} \nTelefone: {l1[2]} \nO que você precisa: {l1[3]} \nPreferência de contato: {l1[4]} \nMotivo da necessidade: {l1[5]}")
   
        case _:
            print("DIGITE 0, 1, 2 OU 3!")
            continue

    input("Pressione alguma tecla para continuar: ")
    