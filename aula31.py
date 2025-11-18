"""
Flag(Bandeira) - Marcar um local
None = Não Valor
is e is not = é ou não -e ( tipo, valor, identidade)
id = identidade
"""

condicao = True
passou_no_if = None

if condicao:
    passou_no_if = True
    print('Faça Algo')
else:
    print('Não faça Algo')

# Testanto a condicao

if passou_no_if is None:
    print('Não Passou no if')
else:
    print('Passou no if')