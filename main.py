import turtle          
import random          
import numpy as np     
import math            
from math import comb  
import matplotlib.pyplot as plt 
import time           

tamanho_carro = int(input("Qual o tamanho do carro? "))
tamanho_ambiente = int(input("Qual o tamanho do ambiente? "))
direcoes = ['C', 'B', 'E', 'D']
n_repeticoes = int(input("Quantas repetições? "))
tempo = float(input("Qual o tempo entre cada passo? "))

# Criando as matrizes (dtype=int garante que são números inteiros 0 ou 1)
atomos_carro = np.ones((tamanho_carro, tamanho_carro), dtype=int) 
atomos_ambiente = np.zeros((tamanho_ambiente, tamanho_ambiente), dtype=int)

posicao_carro = 0

valores_entropia = [] # Lista para guardar os dados para o gráfico final

def ha_atomo(lista):
    return np.any(lista == 1) # retorna True se existe ao menos um 1 na matriz (ou seja, se existe um átomo) para evitar escolher espaços vazios

def trocar_posicao(posicao_antiga, posicao_nova, lista): # só desocupar a posição antiga e ocupar a nova
    lista[posicao_nova[0]][posicao_nova[1]] = 1
    lista[posicao_antiga[0]][posicao_antiga[1]] = 0

def trocar_lista(posicao_antiga, lista):
    global posicao_carro # usando global para acessar a variável de fora da função
    
    lista[posicao_antiga[0]][posicao_antiga[1]] = 0 
    
    # a variável lista é a que ele está saindo
    if lista is atomos_carro: 
        atomos_ambiente[tamanho_ambiente-1][tamanho_ambiente-1] = 1 # ocupa porta no limite inferior direito (-1 porque arrays começam em 0)
        posicao_carro += 1 # saiu do carro, andou pra frente
    elif lista is atomos_ambiente:
        atomos_carro[tamanho_carro-1][0] = 1 # ocupa porta no limite inferior esquerdo (0 também porque arrays começam em 0)
        posicao_carro -=1

def validar_e_trocar_posicao(posicao_antiga, posicao_nova, lista):
    # a variável lista é a que ele está saindo

    # Troca externa
    if lista is atomos_carro:
        # Se estava no limite inferior e está indo uma unidade à esquerda da porta, quer sair.
        if posicao_antiga[0] == tamanho_carro-1 and posicao_nova[1] == -1:
            # Se a outra porta está vazia (aqui é o canto inferior direito)
            if atomos_ambiente[tamanho_ambiente-1][tamanho_ambiente-1] == 0:
                trocar_lista(posicao_antiga, lista)
                return True

    elif lista is atomos_ambiente:
        # A checagem da posição X é diferente: como o limite seria tamanho_ambiente-1 (arrays começam em zero), 
        # e como a porta do ambiente é no canto inferior direito,
        # se a posição é apenas tamanho_ambiente ele está indo para direita da porta, então quer trocar a lista.
        if posicao_antiga[0] == tamanho_ambiente-1 and posicao_nova[1] == tamanho_ambiente:
            # Verifica se o destino no carro (canto inferior esquerdo) está livre
            if atomos_carro[tamanho_carro-1][0] == 0:
                trocar_lista(posicao_antiga, lista)
                return True

    # Troca interna
    max_y, max_x = lista.shape # shape é o tamanho de cada dimensão
    # se está dentro dos limites
    if (0 <= posicao_nova[0] < max_y) and (0 <= posicao_nova[1] < max_x):
        # se o novo espaço está vazio
        if lista[posicao_nova[0]][posicao_nova[1]] == 0: 
            trocar_posicao(posicao_antiga, posicao_nova, lista)
            return True
    return False

def movimentar_aleatoriamente(lista):
    if not ha_atomo(lista): return False
    
    linhas, colunas = np.where(lista == 1) # pega todas as coordenadas preenchidas
    if len(linhas) == 0: return False # por acaso a matriz não é 2D?
    
    idx = random.randrange(len(linhas))
    
    posicao_antiga = (linhas[idx], colunas[idx]) # pega uma posição aleatória preenchida
    
    direcao_escolhida = random.choice(direcoes)
    y, x = posicao_antiga
    
    match direcao_escolhida:
        case 'C': posicao_nova = (y-1, x)
        case 'B': posicao_nova = (y+1, x)
        case 'E': posicao_nova = (y, x-1)
        case 'D': posicao_nova = (y, x+1)
        
    validar_e_trocar_posicao(posicao_antiga, posicao_nova, lista)

# ANIMAÇÃO COM TURTLE

TAMANHO_QUADRADO = 40  # tamanho em px de cada célula 

X_AMBIENTE = -250      
X_CARRO = 100          
Y_BASE = 100           

def configurar_tela():
    janela = turtle.Screen()
    janela.title("Simulação de Entropia")
    janela.setup(800, 600)
    janela.tracer(0) # Desliga animação automática (desenho instantâneo)
    return janela

def desenhar_quadrado(t, x, y, cor):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color("black", cor)
    t.begin_fill()
    for _ in range(4):
        t.forward(TAMANHO_QUADRADO)
        t.right(90)
    t.end_fill()

def desenhar_tudo(t):
    t.clear() # limpa o desenho anterior
    
    t.penup()
    t.goto(0, 250) # vai para o topo da tela
    t.color("black")
    # escreve a posição atual bem grande
    t.write(f"Posição Atual do Carro: {int(posicao_carro)}", align="center", font=("Arial", 16, "bold"))

    # desenhar lista do ambiente
    for i in range(tamanho_ambiente):
        for j in range(tamanho_ambiente):
            x = X_AMBIENTE + (j * TAMANHO_QUADRADO)
            y = Y_BASE - (i * TAMANHO_QUADRADO)
            
            if atomos_ambiente[i][j] == 1:
                cor = "blue"
            else:
                cor = "white"
            
            desenhar_quadrado(t, x, y, cor)
            
    t.penup()
    t.goto(X_AMBIENTE, Y_BASE + 10)
    t.write("Ambiente (Externo)", font=("Arial", 12, "bold"))

    # desenhar lista do carro 
    for i in range(tamanho_carro):
        for j in range(tamanho_carro):
            x = X_CARRO + (j * TAMANHO_QUADRADO)
            y = Y_BASE - (i * TAMANHO_QUADRADO)
            
            if atomos_carro[i][j] == 1:
                cor = "red" 
            else:
                cor = "white"
                
            desenhar_quadrado(t, x, y, cor)

    t.penup()
    t.goto(X_CARRO, Y_BASE + 10)
    t.write("Carro (Motor)", font=("Arial", 12, "bold"))

# EXECUÇÃO DO PROGRAMA

# preparar a animação
janela = configurar_tela()
caneta = turtle.Turtle()
caneta.hideturtle()
caneta.speed(0)

print("Iniciando a simulação...")

for passo in range(n_repeticoes):
    
    movimentar_aleatoriamente(atomos_carro)
    movimentar_aleatoriamente(atomos_ambiente)
    
    # cálculo da Entropia
    total = tamanho_carro**2
    k = int(np.sum(atomos_carro))
    omega = comb(total, k)
    valor_ln = math.log(omega) if omega > 0 else 0
    valores_entropia.append(valor_ln)
    
    desenhar_tudo(caneta)
    janela.update() 
    
    time.sleep(tempo) 

# janela.exitonclick() mantinha a janela aberta até clicar.

# mostrar o gráfico final após o fim da simulação
plt.figure(figsize=(10, 5))
plt.plot(valores_entropia)
plt.title('Evolução da Entropia ao longo do tempo')
plt.xlabel('Passos')
plt.ylabel('Entropia (ln Ω)')
plt.grid(True)

# escreve a posição final na janela do gráfico
mensagem = f"Posição Final do Carro: {int(posicao_carro)}"
plt.figtext(0.5, 0.01, mensagem, ha="center", fontsize=12, bbox={"facecolor":"orange", "alpha":0.5, "pad":5})

plt.show()
