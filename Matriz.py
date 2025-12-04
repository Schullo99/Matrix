import random as rd
import tabulate
import numpy as np
import copy
matriz =[[[rd.randint(1,10)for h in range(3)] for i in range(10)] for j in range(10)]

#print(tabulate.tabulate(matriz))

# matrix = []
# for Linha in range(10):
#     Linha = []
#     for Coluna in range(10):
#         Coluna = []
#         for Pequena in range(3):
#             valor = rd.randint(1,150)
#             valor = chr(valor + 48)
            
#             Coluna.append(valor)
            
#         Linha.append(Coluna)
#     matrix.append(Linha)
# print(matrix)

matrix = []
for Linha in range(3):
    Linha = []
    for Coluna in range(3):
        Coluna = []
        for Pequena in range(3):
            valor = rd.randint(1,4)
            Coluna.append(valor)
        Linha.append(Coluna)
    matrix.append(Linha)
print(tabulate.tabulate(matrix))

matrix_copia_maior = []
for Linha in matrix:
    linha = []
    for coluna in Linha:
        linha.append(coluna.copy())
    matrix_copia_maior.append(linha)
print(matrix_copia_maior)
matrix_copia_menor = copy.deepcopy(matrix)

for linha in matrix_copia_maior:
    for Coluna in linha:
        Maior = 0 
        index_Coluna = 0
        for i in Coluna:
            valor = i
            if Maior < valor:
                Maior = valor
                index_Coluna = Coluna.index(Maior)
        
        Coluna.clear()
        Coluna.append(index_Coluna)
    
print("Matrix dos maiores index")
print(tabulate.tabulate(matrix_copia_maior))



for linha in matrix_copia_menor:
    for Coluna in linha:
        Menor = 999 
        for i in Coluna:
            valor = i
            if Menor > valor:
                Menor = valor
                index_Coluna = Coluna.index(Menor)
        Coluna.clear()
        Coluna.append(index_Coluna) 
print("Matrix dos menor index")
print(tabulate.tabulate(matrix_copia_menor))
