import csv
#Os comentarios são apenas para o meu entendimento

def ler_numeros():
    vet_marcos = []
    while True:
        try:
            #pede para que se coloque os numeros inteiros 
            numero_interio = int(input("digite um numero inteiro positivo (para encerrar digite -1): "))
            #caso seja -1 ele interrompe o codigo 
            if numero_interio == -1:
                break
            #o codigo verifica se o numero é maior q 0 e se for ele manda para a lista
            elif numero_interio > 0:
                vet_marcos.append(numero_interio)
            else:
                #mensagem de erro caso o numero seja invalido
                print("numero invalido")
        except ValueError:
            print("invalido, digite apenas numeros inteiros")

    return vet_marcos

def calcular_divisores(numero):
    divisores = []
    #ve se o numero tem divisores que não sejam 1 e ele mesmo
    for i in range(2, numero):
         #ve se o numero dividido por i tem 0 como resultado
         if numero % i == 0:
             divisores.append(i)
    return divisores

def processar_vetor(vetor):
    resultados = []
    for num in vetor:
        divs = calcular_divisores(num)  
        if len(divs) == 0:
            resultados.append((num, [1, num]))  
        else:
            resultados.append((num, divs))
    return resultados


# Exemplo
#resultados = [(21, [3, 7]), (31, [1, 31])]
def imprimir_resultados(resultados):
    for num, divs in resultados:
        print(f"{num} tem divisores {', '.join(map(str, divs))}")

#parte da biblioteca cvs 
def salvar_csv(resultados, nome_arquivo="relat_marcos.csv"):
    with open(nome_arquivo, mode="w", newline="") as arquivo:
        escritor = csv.writer(arquivo) 
        for num, divs in resultados:
            escritor.writerow([num] + divs)

def main():
    vet_marcos = ler_numeros()                
    resultados = processar_vetor(vet_marcos)  
    imprimir_resultados(resultados)           
    salvar_csv(resultados)                    
    print("\nRelatório gerado em 'relat_marcos.csv'")  

#pa rodar caso seja principal
if __name__ == "__main__":
    main()