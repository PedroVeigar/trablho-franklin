# pelamor de deus pedro, N USA FUNÇÃO PRONTA DO PYHTON

from __future__ import annotations
from dataclasses import dataclass

#classe pilha
class Pilha:
    def __init__(self, tmax:int):
        self.tmax: int = tmax
        self.vetor: list = [None] * self.tmax
        self.topo: int
    
    
    #inciializa a pilha
    def inicializa_pilha(self):
        self.topo = -1


    #retorna se a pilha ta vazia
    def pilha_vazia(self):

        return self.topo == -1
    
    #retorna se a pilha ta cheia
    def pilha_cheia(self):

        return self.topo == self.tmax - 1 #tamax tem q ser -1 pra bater com o topo
    
    #insere elemento na pilha, ou seja, empilhar a pilha S2
    def empilha(self, x: int):
        if not self.pilha_cheia():
            self.topo = self.topo + 1
            self.vetor[self.topo] = x
        else:
            raise ValueError("ta cheia essa pilha meu filho, esvazia ela um pouco pra poder tacar mais coisa")

    
    #remover item da pilha, ou seja, desempilhar a pilha S2
    def desempilha(self):
        if not self.pilha_vazia():
            x = self.vetor[self.topo]
            self.topo = self.topo - 1
        else:
            raise ValueError("a pilha ta vazia meu chapa, não da pra tirar mais do pobre q n tem nada!")
        return x

    #ver o elemento do topo da pilha
    def elemento_topo(self):
        if not self.pilha_vazia():
            return self.vetor[self.topo]
        else:
            raise ValueError("a pilha ta vazia meu chapa, taca algo dentro dela e dps tenta ver oq tem!")