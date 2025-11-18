'''
Formatação básica de strings

s - string
d - int
f - float
.<número de digitos>f   ex.: print(f'1254.3658:.2f')
x ou X ( hexadecimal)
(Caractere)(><^)(quantidade) ex.: print(f'{texto:-^30}')
> esquerda
< Direita
^ Centro
Sinal + ou -
Ex.: 0>-100,.1f
Conversion flags - !r !s !a
'''
numero = 124.2568475
texto = 'Rodrigo Ruas Moreno'
print(f'{numero:.2f}')
print(f'{texto:-^30}')