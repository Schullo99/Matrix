valor = int(input("Insira um número para descobrir a sequência de Fibonacci"))

i = 1
d = 1
while valor > i:
    reserva = i
    i += d
    d = reserva
    
print(i)    
print(valor)