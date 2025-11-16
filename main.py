import random

tamanho_carro = 3
tamanho_ambiente = 5
direcoes = ['C', 'B', 'E', 'D']
posicao_carro = 0
n_repeticoes = 1000

atomos_carro = [[1 for _ in range(tamanho_carro)] for _ in range(tamanho_carro)] # criando matrizes 2D
atomos_ambiente = [[0 for _ in range(tamanho_ambiente)] for _ in range(tamanho_ambiente)]
# Em matrizes 2D, o padrão é [y][x]. O código segue esse padrão (por mais confuso que seja)

def movimentar_aleatoriamente(lista):
    if not ha_atomo(lista): return False
    direcao_escolhida = random.choice(direcoes)
    y_aleatorio = random.randrange(0, len(lista)) # vai de 0 até o tanto de linhas
    x_aleatorio = random.randrange(0, len(lista[0])) # vai de 0 até o tanto de colunas
    while lista[y_aleatorio][x_aleatorio] == 0: # Se cair num espaço vazio, sortear um até achar um preenchido
        y_aleatorio = random.randrange(0, len(lista))
        x_aleatorio = random.randrange(0, len(lista[0]))
    match direcao_escolhida: # mudando y e x baseado na direção
        case 'C':
            posicao_nova = (y_aleatorio-1, x_aleatorio)
        case 'B':
            posicao_nova = (y_aleatorio+1, x_aleatorio)
        case 'E':
            posicao_nova = (y_aleatorio, x_aleatorio-1)
        case 'D':
            posicao_nova = (y_aleatorio, x_aleatorio+1)
    validar_e_trocar_posicao((y_aleatorio, x_aleatorio), posicao_nova, lista)

def validar_e_trocar_posicao(posicao_antiga, posicao_nova, lista):
    if lista is atomos_carro and posicao_nova[0]==tamanho_carro-1 and posicao_nova[1]==-1 and atomos_ambiente[tamanho_ambiente-1][tamanho_ambiente-1] == 0:
        # Se dentro do carro, estamos no Y mais baixo possível, X indo pra esquerda,
        # e canto inferior direito do ambiente estiver vazio:
        trocar_lista(posicao_antiga, lista)
        return True
    elif lista is atomos_ambiente and posicao_nova[0]==tamanho_ambiente-1 and posicao_nova[1]==tamanho_ambiente and atomos_carro[tamanho_carro-1][0] == 0:
        # Ou, se no ambiente, estamos no Y mais baixo possível, X indo pra direito,
        # e canto inferior esquerdo do carro estiver vazio:
        trocar_lista(posicao_antiga, lista)
        return True
    # Agora, verificando se está tentando ir para fora dos limites
    elif lista is atomos_carro and not ((0 <= posicao_nova[0] < tamanho_carro) and (0 <= posicao_nova[1] < tamanho_carro)): 
        return False
    elif lista is atomos_ambiente and not ((0 <= posicao_nova[0] < tamanho_ambiente) and (0 <= posicao_nova[1] < tamanho_ambiente)): 
        return False
    # Se não está tentando ir para fora/dentro nem está tentando ir para fora dos limites,
    else: 
        if lista[posicao_nova[0]][posicao_nova[1]] == 0: 
            # Fazemos a mudança da posição dentro da mesma lista
            trocar_posicao(posicao_antiga, posicao_nova, lista)
            return True
        else:
            print("Está ocupado!")
            return False

def trocar_lista(posicao_antiga, lista):
    print(f"Trocou lista estando em {posicao_antiga}")
    global posicao_carro # Precisamos usar global pra acessar a mesma variável fora dessa função
    lista[posicao_antiga[0]][posicao_antiga[1]] = 0 # Desocupar espaço
    if lista is atomos_carro: 
        atomos_ambiente[tamanho_ambiente-1][tamanho_ambiente-1] = 1 # Ocupar a porta
        posicao_carro+=1
    elif lista is atomos_ambiente:
        atomos_carro[tamanho_carro-1][0] = 1
        posicao_carro-=1

def trocar_posicao(posicao_antiga, posicao_nova, lista):
    print(f"Trocou posição de {posicao_antiga} para {posicao_nova}")
    lista[posicao_nova[0]][posicao_nova[1]] = 1
    lista[posicao_antiga[0]][posicao_antiga[1]] = 0 # ocupando e desocupando espaço

def ha_atomo(lista):
    return any(1 in sublist for sublist in lista) # Isso vê se existe um 1 na matriz 2D dada

# ANIMAÇÃO E GRÁFICO
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np
import math
from math import comb   # Python oficial, desde versão 3.8

def matriz_combinada():
    carro = np.array(atomos_carro)
    amb = np.array(atomos_ambiente)

    h_car, w_car = carro.shape
    h_amb, w_amb = amb.shape

    h_total = max(h_car, h_amb)
    w_total = w_car + w_amb

    M = np.zeros((h_total, w_total))

    # posicionar carro à esquerda
    M[h_total - h_car:, :w_car] = carro

    # posicionar ambiente à direita
    M[h_total - h_amb:, w_car:] = amb

    return M

def desenhar_matriz(ax, matriz):
    matriz = np.array(matriz)
    h, w = matriz.shape

    ax.clear()

    # fundo branco
    ax.imshow(np.ones((h, w)), cmap="gray", vmin=0, vmax=1, origin='upper')

    # grade
    ax.set_xticks(np.arange(-0.5, w, 1))
    ax.set_yticks(np.arange(-0.5, h, 1))
    ax.grid(color='black', linewidth=1)

    # átomos
    ys, xs = np.where(matriz == 1)
    ax.scatter(xs, ys, s=180, c="black")

    ax.set_aspect("equal")  # garante células iguais


def atualizar(frame):
    # mover átomos
    movimentar_aleatoriamente(atomos_carro)
    if ha_atomo(atomos_ambiente):
        movimentar_aleatoriamente(atomos_ambiente)

    # desenhar matrizes
    desenhar_matriz(ax_amb, atomos_ambiente)
    desenhar_matriz(ax_car, atomos_carro)

    # títulos
    ax_amb.set_title("Ambiente")
    ax_car.set_title(f"Carro (pos = {posicao_carro})")

    # cálculo de ln(Ω)
    total = tamanho_carro**2
    k = np.sum(atomos_carro)
    omega = comb(total, k)
    valor_ln = math.log(omega)

    # guardar valor
    dados_entropia.append(valor_ln)

    # atualizar gráfico
    linha_graf.set_data(range(len(dados_entropia)), dados_entropia)
    ax_graf.set_xlim(0, max(10, len(dados_entropia)))

    return []

fig, (ax_amb, ax_car, ax_graf) = plt.subplots(1, 3, figsize=(13, 4))

ax_amb.set_title("Ambiente")
ax_car.set_title("Carro")

dados_entropia = []

linha_graf, = ax_graf.plot([], [], linewidth=2)
ax_graf.set_title("Entropia ~ ln(Ω)")
ax_graf.set_xlabel("Iteração")
ax_graf.set_ylabel("ln(Ω)")
ax_graf.set_xlim(0, n_repeticoes)

# alinhar visualmente as alturas
ax_amb.set_title("Ambiente (5×5)")
ax_car.set_title("Carro (3×3)")

dados_entropia = []
anim = FuncAnimation(fig, atualizar, frames=n_repeticoes, interval=80, blit=False)
plt.show()

print(f"{atomos_ambiente}")
print(atomos_carro)
print(posicao_carro)
