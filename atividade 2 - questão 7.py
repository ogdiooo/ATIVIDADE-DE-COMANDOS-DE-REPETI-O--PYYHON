total = 0
quantidade = 0
acima_30 = 0
abaixo_15 = 0

while True:
    temp = float(input("Digite a temperatura (999 para encerrar): "))

    if temp == 999:
        break

    total += temp
    quantidade += 1

    if temp > 30:
        acima_30 += 1

    if temp < 15:
        abaixo_15 += 1

# Resultados
print("\n=== RESULTADO FINAL ===")

if quantidade > 0:
    media = total / quantidade
else:
    media = 0

print("Quantidade de temperaturas:", quantidade)
print("Média das temperaturas:", media)
print("Acima de 30°C:", acima_30)
print("Abaixo de 15°C:", abaixo_15)