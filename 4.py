def main():
    #Processamento
    sequencia = list(range(10, 1001, 10))
    s_str = [str(num) for num in sequencia]
    numeros = ", ".join(s_str) + "."

    #Saida de dados
    print(numeros)

if __name__ == '__main__':
    main()
