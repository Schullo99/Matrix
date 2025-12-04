from lib import *
import random
WIDTH = 100 
HEIGHT = 100
PIXEL = 10

def posicao_valida(y,x):
    if x < 0:
        return False
    if x >= WIDTH:
        return False
    if y < 0:
        return False
    if y >= HEIGHT:
        return False
    
def conta_vizinhos_vivos(map, x, y):
    quantidade = 0

    if posicao_valida(y-1,x-1) and (map[y-1][x-1])['color'] == (0,0,0):
        quantidade += 1
    if posicao_valida(y,x-1) and (map[y][x-1])['color'] == (0,0,0):
        quantidade += 1
    if posicao_valida(y-1,x+1) and (map[y-1][x+1])['color'] == (0,0,0):
        quantidade += 1
    if posicao_valida(y,x) and (map[y][x])['color'] == (0,0,0):
        quantidade += 1
    if posicao_valida(y+1,x-1) and (map[y+1][x-1])['color'] == (0,0,0):
        quantidade += 1
    if posicao_valida(y+1,x+1) and (map[y+1][x+1])['color'] == (0,0,0):
        quantidade += 1

    return quantidade

    

def comportamento(e, e_map):
    vizinhos = conta_vizinhos_vivos(e_map, e['x'], e['y'])
    vivo = e['color'] = (0,0,0)

    if vivo:
        if vizinhos < 2 or vizinhos > 3:
            if random.randint(1,4) != 1:
                e['color'] = (255,255,255)
    else:
        if vizinhos == 3:
            e['color'] = (0,120,120)

celula_morta = {
    'func' : comportamento,
    'color' : (255,255,255),
    'z' : 1,
    'label': 'celula'
}
celula_viva = {
    'func' : comportamento,
    'color' : (0,0,0),
    'z' : 1,
    'label': 'celula'
}

mapa_de_entidade = get_map(WIDTH, HEIGHT, PIXEL)

for i in range(HEIGHT):
    for j in range(WIDTH):
        mapa_de_entidade[i][j] = celula_morta.copy()

mapa_de_entidade[49][50] = celula_viva.copy()
mapa_de_entidade[50][50] = celula_viva.copy()
mapa_de_entidade[51][50] = celula_viva.copy()
start(mapa_de_entidade,actions_per_second=2)