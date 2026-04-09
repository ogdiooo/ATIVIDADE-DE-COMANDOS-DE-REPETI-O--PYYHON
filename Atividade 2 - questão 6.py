total = 0
quantidade = 0

while True:
    valor = float(input("Digite o valor da venda (0 para sair): "))
    if valor == 0:
        break

    total += valor
    quantidade += 1

# Calculo de media
if quantidade > 0:
    media = total / quantidade
else:
    media = 0

print("Total vendido:", total)
print("Quantidade de vendas:", quantidade)
print("Média das vendas:", media)