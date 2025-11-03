def main():
    #Processamento
    soma = 0
    print("Digite um conjunto de 100 números inteiros e descubra o valor médio dos mesmos:")
    for i in range (1, 101):
        numeros = int(input())
        soma += numeros
        media = soma / 100
    #Saida de dados
    print(f"O valor médio é igual a {media}")

if __name__ == '__main__':
    main()
