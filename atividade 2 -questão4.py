while True:
    #Leitura dos valores
    valor1 = float(input('Digite o primeiro valor: '))
    valor2 = float(input('Digite o segundo valor: '))

    # calcula da soma
    soma = valor1 + valor2

    # Exibir resultados
    print('A Soma é:', soma)

    # Pergunta para novo calculo
    resposta = input('Novo cálculo (S/N)?').upper()

    if resposta == "N":
        print("Fim dos Cálculos")
        break
    elif resposta != "S":
        print('Resposta inválida! Encerrando...')
        break