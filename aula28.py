'''
EXERCICIO
Peça ao usuário para digitar seu nome
Peça ao usuário para digitar sua idade
Se nome e idade forem digitados:
    exiba:
        Seu nome é (nome)
        Seu nome invertido é (Nome Invertido)
        Seu nome contém (ou não) espaços
        Seu Nome tem (n) letras
        A primeira letra do seu nome é (letra)
        A última letra do seu nome é (letra)
    se nada for digitado:
        Exiba "Desculpe, você campos vazios."

'''

nome = input('Digite seu nome? ')
idade = input('Digite sua idade? ')


if nome and idade :
    print(f'Seu Nome é {nome}')
    print(f'Seu Nome invertido é {nome[::-1]}')
    if ' ' in nome:
        print('Seu nome contém espaços')
    else:
        print('Seu Nome não contém espaços:')
    print(f'Seu Nome é {nome}')
    print(f'Seu Nome tem {len(nome)} letras')
    print(f'A primeira letra do seu nome é {nome[0]}')
    print(f'A última letra do seu nome é {nome[-1]}')
else:
    print('Desculpe, você deixou campos vazios.')

