import pygame
import numpy as np
import numpy.random as rd
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

# jeu de la vie sans memoire

echelle = ListedColormap(['black', 'white'])

"creer une grille U avec que des cases morte"

def univers(n):
    return [[0 for _ in range(n)] for _ in range(n)]


"donne vie a des cases de U"

def init_jeu(n, p):
    U = univers(n)
    for i in range(n):
        for j in range(n):
            if rd.random() < p:
                U[i][j] = 1
    return U


"modifie l'etat de chaque case"

def une_sim(U, n):
    mort, vivante = [], []
    for a in range(n):
        for b in range(n):
            vois = voisine(U, a, b)
            if U[a][b] == 1:
                if vois < 2 or vois > 3:
                    mort.append((a, b))
            else:
                if vois == 3:
                    vivante.append((a, b))
    for i, j in mort:
        U[i][j] = 0
    for i, j in vivante:
        U[i][j] = 1
    return U


"permet de voir les cases qui entoure la case de coordoonnes (i, j)"

def voisine(U, i, j):
    compt = 0
    n = len(U)
    voisines = [(i-1, j-1), (i-1, j), (i-1, j+1), (i, j-1), (i, j+1), (i+1, j-1), (i+1, j), (i+1, j+1)]
    for a, b in voisines:
        if 0 <= a < n and 0 <= b < n and U[a][b] == 1:
            compt += 1
    return compt


"repete a l'infini la simulation et l'affiche"

def simulation(n, p):
    U = init_jeu(n, p)
    plt.ion()
    fig, ax = plt.subplots()
    while plt.get_fignums():
        ax.clear()
        ax.imshow(U, cmap=echelle)
        plt.draw()
        plt.pause(0.5)
        U = une_sim(U, n)
    plt.ioff()
    plt.show()


"bloc se deplacant et se repetant tant qu'il n'y a pas de collision"

def planeur(n):
    U = univers(n)
    U[10][12], U[11][13], U[12][12], U[12][11], U[12][13]= 1, 1, 1, 1, 1
    return U


"permet d'afficher sur une grille le bloc en question"

def afficher(G):
    plt.imshow(G, cmap=echelle)
    plt.show()


# jeu de la vie avec memoire "pas forcement utile d'utiliser un dico"
#
#
# "initialise le jeu mais avec un dico"
#
# def init_jeu_v2(n, p):
#     D = {}
#     for i in range(n):
#         for j in range(n):
#             if rd.random() < p:
#                 D[(i,j)] = 1
#             else D[(i,j)] = 0
#     return D
# "fait une seul simulation mais avec en ayant en memoire les positions des cases"
#
# def une_simu_v2(D):
#     n = len(D)
#     D_2 = D[::]
#     for i in range(n):
#         for j in range(n):
#             vois = D[(i-1, j-1)] + D[(i-1, j)] + D[(i-1, j+1)] + D[(i, j-1)] + D[(i, j+1)] + D[(i+1, j-1)] + D[(i+1, j)] + D[(i+1, j+1)]
#             if D[(i,j)] == 1 and vois > 3 or vois < 2:
#                 D_2[(i,j)] = 0
#             elif D[(i,j)] == 0 and vois == 3:
#                 D_2[(i,j)] = 1
#     return D_2
#
# def simulation_v2(n,p):
#     D = init_jeu_v2(n, p)
























