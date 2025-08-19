while True:
    x = int(input("Digite um número de 0 a 20: "))
    
    if x > 20:
        print("Número fora do intervalo permitido. Tente novamente.")
    else:
        print("Você digitou o número:", x)
        break