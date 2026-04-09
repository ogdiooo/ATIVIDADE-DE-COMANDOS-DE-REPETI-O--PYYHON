menos_21 = 0
mais_50 = 0

for i in range(10):
    idade = int(input(f"Digite a idade da {i+1}ª pessoa: "))

    if idade < 21:
        menos_21 += 1
    elif idade > 50:
        mais_50 += 1

print("Total de pessoas com menos de 21 anos:", menos_21)
print("Total de pessoas com mais de 50 anos:", mais_50)