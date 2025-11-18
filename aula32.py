'''
Faça um programa que peça ao usuário para digitar um número inteiro,
informe se este número é par ou ímpar. Caso o usuário não digite um número inteiro,
informe que não é um número inteiro
'''
# try:
#     numero = int(input('Digite um numero: '))
#     if numero % 2 == 0:
#          print(f'O Número digitado {numero} é Par')
#     else:
#          print(f'O Número digitado {numero} é Ímpar')
# except:
#      print('O Número digitado não é inteiro!')

'''
Faça um programa que pergunte a hora ao usuárioe, baseando-se no horário
descrito, exiba a saudação apropriada.
Ex.: Bom dia 0-11, Boa Tarde 12-17 e boa noite 18-23
'''
# import emoji

# hora = input('Digite a hora atual: ')
# minuto = input('Digite os minutos atuais: ')

# try:
#     hora = int(hora)
#     minuto = int(minuto)
#     if hora >= 0 and hora <= 11:
#         print(emoji.emojize('Bom Dia, Hora Atual {}:{} :sun:'.format(hora, minuto))) 
#     elif hora >= 12 and hora <= 17:
#         print(emoji.emojize('Boa Tarde, Hora Atual {}:{} :sunrise:'.format(hora, minuto))) 
#     elif hora >= 18 and hora <= 23:
#         print(emoji.emojize('Boa Noite, a hora atual é {}:{} :crescent_moon:'.format(hora, minuto)))
#     else:
#         print('Esta Hora não existe.')
# except:
#     print('Você não Digitou números correspondentes.')


'''
Faça um programa que peça o primeiro nome do usuáriio. Se o nome tiver 4 letras ou 
menos escreva "Seu nome é curto", se tiver 5 e 6 letras, escreva 
"Seu nome é normal", maior que 6 escreva "Seu nome é muito grande"
'''

nome = input('Digite seu Nome: ')

tamanho_nome = len(nome)

if tamanho_nome <= 4:
    print(f'O nome {nome} tem {tamanho_nome} letras e tem tamanho pequeno')
if tamanho_nome == 6 and tamanho_nome == 5:
    print(f'O nome {nome} tem {tamanho_nome} letras e tem tamanho normal')
if tamanho_nome > 7:
    print(f'O nome {nome} tem {tamanho_nome} letras e tem tamanho grande')
    
