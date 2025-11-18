
#!Introdução ao try/except
# try -> tentar executar o código
# except -> ocorreu algum erro ao tentar executar

numero = input('Digite um número: ')


try:
    print('STR = ', numero)
    numero_float = float(numero)
    print('FLOAT = ', numero_float)
    print(f'o Dodro do número {numero} é {numero_float * 2:.1f}')
except:
    print('Isso não é um número!')

