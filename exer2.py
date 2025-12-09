# valor = int(input("Insira um número para ser fatorado"))
# valor_fatorado = []

# while valor != 1:
#     divisor = 2
#     if valor % 2 == 0:
#         valor = valor / 2
#         print(valor)
#         valor_fatorado.append(valor)
#     else:
#         while valor % divisor != 0:    
#             divisor += 1
#         valor = valor / divisor 
#         valor_fatorado.append(valor)
# print(valor)
# print(valor_fatorado)

valor = int(input("Insira um número para fazer o fatorial"))    

for i in range(1, valor):
    valor = valor * i
    print(valor)