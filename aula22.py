'''
and(e) / or(ou) / not(não)

or - qualquer condição verdadeira avalia
toda a expressão como verdadeira.
Se Qualquer valor for considerado verdaeiro, 
a expressão inteira será avaliada naquele valor.
São considerados falsy
0 / 0.0 / '' / False
També existe o NONE que é 
usado para representar um não valor
'''

entrada = input('(E)ntrar ou (S)air: ')
senha = input('Digite a sua senha: ') or 'Sem Senha'

password = '123456'

if (entrada == 'E' or entrada == 'e') and senha == password:
    print('Acesso Autorizado')
else: 
    print('Acesso Negado')


# Avaliação de Curto Circuito
print(True or 0 or False)