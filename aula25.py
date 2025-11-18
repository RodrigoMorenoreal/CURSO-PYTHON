'''
Interpolação Básica de Strings
s - string
d e 1 - int
f - float
x e X - Hexadecimal (ABCDEF0123456789)
'''

nome = 'Rodrigo'
preco = 1000.95897643
variavel = '%s, o preço é R$%.2f' % (nome, preco)

print(variavel)
print('O Hexadecimal de %d é %08X' % (1500, 1500))
