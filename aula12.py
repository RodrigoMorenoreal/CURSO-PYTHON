print('-+-+  CALCULANDO O IMC  +-+-')

nome = str(input('Digite o Seu Nome: '))
altura = float(input('Digite sua Altura: '))
peso = float(input('Digite o seu peso em Kg: '))

imc = peso / altura ** 2

print(f'{nome} tem {altura}m de altura,')
print(f'pesa {peso}Kg e seu IMC é {imc:.2f}')
               