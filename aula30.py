'''
#! CONSTANTE = "Variáveis" que não vão mudar

Muitas condições no mesmo if(ruim)
        <- Contagemde Complexidade (ruim)
'''

velocidade = 50 # VElocidade do Carro Atual
local_carro = 100 # local em que o carro está na estrada

RADAR_1 = 60 # velocidade máxima do radar 1
LOCAL_1 = 100 # local onde o radar 1 está
RADAR_RANGER = 1 # A distância onde o radar pega


carro_passou_radar1 = local_carro <= (LOCAL_1 + RADAR_RANGER) and local_carro >= (LOCAL_1 - RADAR_RANGER)
carro_passou_velocidade_radar1 = velocidade > RADAR_1
multa_aplicada = carro_passou_radar1 and carro_passou_velocidade_radar1

if carro_passou_radar1:
    print('Carro passou no Radar 1')
if carro_passou_velocidade_radar1:
    print('Carro passou da velocidade do Radar 1 ')
if multa_aplicada:
    print('Carro excedeu Velocidade. Foi Aplicado Multa!')