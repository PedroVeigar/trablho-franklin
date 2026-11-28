from pilha import Pilha

#notação pósfixa(98765.76543.-54321.32109.-*) essa desgraça aqui linda
#só deixar um recado aqui meu caro franklin, dependendo doq vc ver aqui, apenas aceite S2, dito isso:
#PONTEIRO É PONTEIRO, CAIXINHA É CAIXINHA 
#UM É UMA COISA, O OUTRO É OUTRA COISA
#UM APONTA, O OUTRO É APONTADO
#UM É ATIVO, O OUTRO É PASSIVO
#AMÉM, AXÉ, SHALOM, NAMASTÊ


#1: criar a pilha
#2: empilhar até achar um sinal
#3: achou o sinal, verifica se todos os 3 itens tão certos ou se ta faltando coisa
#4 deu tudo certo, faz a conta e reemplilha o resultado e volta a empilhar
#5: se deu merda, informa o erro, retorna o erro, e para de fazer conta
#6: segue a vida meu caro franklin!


#fazer todas as contas
def conta(a:int, b:int, operador:str):
    if operador == "*":
        resultado: int = a * b
    if operador == "/":
        resultado = a / b
    if operador == "-":
        resultado = a - b
    if operador == "+":
        resultado = a + b

    return resultado

#ver se as coisas que chegaram antes de fazer alguma operação são os numeros e operadores esperados
def ver_erro(parte, item, quanti, n2)-> bool:
    certo: bool = True
    #primeiro erro, temos um operador na pilha agr, ele tem dois numeros pra fazer a conta?
    if parte == "começo":
        if quanti < 2:
            print("erro incrivel: temos um operador sem numeros, que lindo!")
            certo = False


    #segundo, o operador tem numeros, mas a poeração é uma divisão e o segundo é zero?
    if parte == "meio":
        if item == "/" and n2 == 0:
            print("erro quebra barraco: ta tentando dividir por 0 meu chapa, per favore, não quebre as leis da matematica")
            certo = False


    #terceiro, tem mais de um numero na pilha e não tem mais operador pra fazer conta?
    if parte == "fim":
        if quanti > 1:
            print("errou feio, errou rude!: ta faltando o operador aqui meu chapa, ta errado essa coisa linda")
            certo = False


    #se passou por tudo isso e ainda sim deu True, então meu caro, ta tudo certo e cheiroso
    return certo

#agora vamos para as funções de mexer no arquivo txt S2

#converter os numeros que estavam em str para int
def str_para_int(s: str):
    converte: int
    if s == "1":
        converte = 1
    if s == "2":
        converte = 2
    if s == "3":
        converte = 3        
    if s == "4":
        converte = 4
    if s == "5":
        converte = 5
    if s == "6":
        converte = 6
    if s == "7":
        converte = 7        
    if s == "8":
        converte = 8
    if s == "9":
            converte = 9
    if s == "0":
            converte = 0
    
    return converte


#agora, tranformar a str gigante do arquivo numa lista com os elementos separados

def str_para_notacao(nota: str):
    lista: list = []
    numero: int = 0
    tem_numero: bool = False
    
    #pega a str e vai adiconando os numeros até achar o ponto
    for coisa in nota:
        if coisa in "0123456789":
            numero = numero  * 10 + str_para_int(coisa) #adiciona o numero, pula ele pra proxima casa e adiona o proximo até ficar completo
            tem_numero = True
        
        #se achou um ponto, ve se tem um numero no "numero" e taca na lista que vai ser avaliada
        elif coisa == ".":
            if tem_numero:
                lista.append(numero)
                numero = 0 #reseta o numero
                tem_numero = False #volta a variavel pra ser false
        #se acho um operador
        elif coisa in "+-*/":
            if tem_numero: #tem um numero colado no operador
                lista.append(numero)#da append no numero
                numero = 0 #reseta ele
                tem_numero = False # não tem mais numero
            lista.append(coisa) #da append no operador

    if tem_numero: #não tem ponto no final e tem um numero
        lista.append(numero) #da append no numero que faltou colocar

    return lista #retorna a linha da notação convertida em lista do python


#contar quantos elementos tem na lista
def tamanho_notacao(lista: list):
    tamanho: int = 0 #não tem nada inicialmente

    for itens in lista: #roda a lista e soma 1 no tamanho pra cada coisa nela
        tamanho = tamanho + 1

    return tamanho


#bom agora, vamos ver a função que faz todo o proceso de avalização se a notação da certo 

#o nome pode ser meio ruim, mas a ideia é empilhar e desempilhar os numeros e os operadores e chamar a verificação, dai se der certo, chama a conta
# e volta pra pilha
def empilha_desempilha(lista: list, tamanho: int, pilha: Pilha):

    quanti: int = 0
    continuar: bool = True
    i: int = 0
    #e vamos nós para o grande loop de desempilhar a lista da notação até ela acabar
    while i < tamanho and continuar:
        item = lista[i]

        if item == "+" or item == "-" or item == "*" or item == "/": #se for empilhar operador:
            if not ver_erro("começo", item, quanti, None):# ver se tem itens o bastante pra fazer conta
                continuar = False
            else: #se tiver, desempilha os ultimos dois
                n2 = pilha.desempilha()
                n1 = pilha.desempilha()

                if not ver_erro("meio", item, quanti, n2): # ver se não será uma divisão por 0
                    continuar = False
                else: # se não for, a conta é feita e reempilhada e é diminuido um no tamanho da pilha
                    resultado: int = conta(n1, n2, item)
                    pilha.empilha(resultado)
                    quanti = quanti  - 1

        else: #se for empilhar numero
            pilha.empilha(item)
            quanti = quanti + 1
        
        i = i + 1

    if continuar and not ver_erro("fim", None, quanti, None):# se achou erro no final, para tudo e mostra o erro
        continuar = False

    if continuar:#se temrinou tudo e n viu erro, retorna o resultado final
        return pilha.desempilha()
    
    return None
