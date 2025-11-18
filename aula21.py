'''
OPERADORES LÓGICOS

and(e) / or(ou) / not(não)

and - todas as condições precisam ser verdadeiras.
Se qualquer valor for considerado falso a expressão inteira será avaliada naquele valor
São considerados false 
0 / 0.0 / '' / False
também existe o tipo NONE que é 
usado para representar um não valor
'''

entrada = input('(E)ntrar ou (S)air: ')
senha = input('Digite a sua senha: ')

password = '123456'

if entrada == 'E' and senha == password:
    print('Acesso Autorizado')
else: 
    print('Acesso Negado')