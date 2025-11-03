def main():
    #Processamento
    maior = 0
    print("Digite um conjunto de 100 números inteiros positivos e descubra o maior deles.")
    for i in range(100):
        numeros = int(input())
        if numeros > maior:
            maior = numeros
    #Saida de dados
    print(f"O maior número é o {maior}")

if __name__ == '__main__':
    main()
