#sem função
print("Olá, mundo!")
print("Olá, mundo!")
print("Olá, mundo!")

#com função
def exibirMensagem():
    print("Olá mundo!")

    exibirMensagem()
    exibirMensagem()
    exibirMensagem()

    # função com parâmetro
    def saudar(nome):
        print(f"olá {nome}!")

        saudar("Gaby")
        
        #parâmetros obrigatórias
def exibirBoasVindas(pessoa, mensagem):
    print(f"{mensagem}, {pessoa}")

exibirBoasVindas("Ana", "Bom dia")

def exibirBoasMensagens(mensagem= "Olá", pessoa= "João"):
    print(f"{mensagem}, {pessoa}")

            # Função que retorna um valor
def calcularMedia(nota1, nota2):
    media = (nota1 + nota2) / 2
    return media
            
resultado = calcularMedia(8.0, 9.0)
print(f"Media: {resultado}")

# Função que retorna multiplos valores
def obterMaiorMenor(a,b,c):
    maior = max(a,b,c)
    menor =min(a,b,c)
    return maior, menor

maxValor, minValor = obterMaiorMenor(10,5,8)
print(f"Maior: {maxValor} e menor: {minValor}")
    