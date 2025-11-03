def main():
    #Processamento
    pares = 0
    impares = 0
    print("Digite um conjunto de 100 números inteiros positivos e descubra a quantidadede de números pares e números ímpares contidos no mesmo.")
    for i in range (1, 101):
        numeros = int(input())
        if numeros % 2 == 0:
            pares += 1
        else:
            impares += 1
            
    #Saida de dados
    print("Quantidade de numeros pares:")
    print(pares)
    print("Quantidade de numeros impares:")
    print(impares)

if __name__ == '__main__':
    main()
