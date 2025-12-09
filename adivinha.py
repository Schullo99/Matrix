import random

# numero = random.randint(1,11)

# adivinha = int(input("Informe um número"))
# tentativas = 0
# while numero != adivinha:
#     print("tente de novo")
#     adivinha = int(input("Informe um número"))
#     tentativas += 1

# print(f"o número de tentativas foi de {tentativas}")

numero = random.randint(1,11)

adivinha = int(input("Informe um número"))
tentativas = 0
while True: 
    if adivinha == numero:
        break
    else:
        print("tente de novo")
        adivinha = int(input("Informe um número"))
        tentativas += 1

print(f"o número de tentativas foi de {tentativas}")