estoque = int(input("Digite a quantidade inicial em estoque: "))

while True:
    venda = int(input("Digite a quantidade vendida (0 para sair): "))

    if venda == 0:
        break

    if venda > estoque:
        print("Estoque insuficiente!")
        continue

    estoque -= venda
    print("Estoque atual:", estoque)

    if estoque < 10 and estoque > 0:
        print("Estoque baixo! Repor imediatamente.")

    if estoque == 0:
        print("Estoque zerado! Programa encerrado.")
        break