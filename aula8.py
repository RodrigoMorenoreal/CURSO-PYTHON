nome = input('Digite o seu Nome? ')
sobrenome = input('Digite seu Sobrenome? ')
idade = int(input('Digite sua idade? '))
ano_nascimento = int(input('Digite seu ano de Nascimento?(Ex.: 2025) '))
maior_de_idade = idade >= 18
altura_metros = float(input('Digite sua Altura? '))

print('Nome:', nome)
print('Sobrenome:', sobrenome)
print('Idade:', idade)
print('Ano de Nascimento:', ano_nascimento)
print('É maior de idade? ', maior_de_idade)
print(f'Altura em metros {altura_metros}m')
