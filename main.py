#por agora, eu vou deixar aqui na main só o codigo pra importar o arquivo e o que vai começar as operações
# e pra inciiar o teste

from pilha import Pilha
from poxfixa import empilha_desempilha, str_para_notacao, tamanho_notacao

#le po arquvio, usa as funções que fazem a conversão e seguimos a vida!
def testar_notacao(caminho: str):
    #abre o arquivo com o nome que a gente quer
    arquivo = open(caminho, "r")
    numero_teste: int = 0
    #faz as listas do arquivo
    for linha in arquivo:
        lista = str_para_notacao(linha)
        tamanho: int = tamanho_notacao(lista)

        if tamanho > 0: #vai ifnograr se aparecer alguma linha com uma notação vaiza
            numero_teste = numero_teste + 1 #vai contar cada teste individualmente
            pilha: Pilha = Pilha(tamanho) #a pilha pra cada teste diferente
            pilha.inicializa_pilha() # inicializa a pilha para fazer os testes

            print("teste", numero_teste, ":", linha)#mostrar cada teste
            resultado_final = empilha_desempilha(lista, tamanho, pilha)

            if resultado_final != None:
                print("resultado final:", resultado_final)#printa o resultado se ele der certo
            print("^----^") 
            print("")


    arquivo.close()


#aqui a gente roda tudo
nome_arquivo: str = input("meu caro professor franklin, qual seria o nome do arquivo que deseja testar? ")
testar_notacao(nome_arquivo)