lista1 = []

for i in range(11):
    valor = int(input(f"Informe o valor {i}/10 = "))
    lista1.append(valor)
maior = 0   
for percorrer in lista1:
    if percorrer > maior:
        print(f"Este número {percorrer} é maior que {maior}")
        maior = percorrer
    


                        