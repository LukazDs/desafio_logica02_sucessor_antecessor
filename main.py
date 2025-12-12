def sucNumero(a):
    return (a + 1)

def antNumero(a):
    return (a - 1)

def gerarAntSucNumero():
    numInteiro = int(input('Digite um número inteiro: '))
    
    antecessor = antNumero(numInteiro)
    sucessor = sucNumero(numInteiro)
    
    print(f'\nO antecessor e sucessor de {numInteiro} são respectivamente {antecessor} e {sucessor}')

gerarAntSucNumero()
