maior = None

while True:
    n = int(input("Digite um número (0 para parar): "))
    
    if n == 0:
        break
    
    if maior is None or n > maior:
        maior = n

if maior is not None:
    print("O maior número digitado foi:", maior)
else:
    print("Nenhum número foi digitado.")