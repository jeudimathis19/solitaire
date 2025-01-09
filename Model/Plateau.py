from random import random, shuffle

from Model.Deplacement import *
from Model.Position import *
from Model.debug import debug


#
# Le plateau représente la grille où sont placées les billes (pegs).
# Il constitue le coeur du jeu car c'est dans ce fichier
# où vont être programmées toutes les règles du jeu.
#
# Un plateau sera simplement une liste de liste.
#
# Pour simplifier l'implémentation, on imposera que toutes les lignes possèdent
# le même nombre de cases (tableau 2D régulier).
#
# Les cases du plateau ne pourront contenir que None pour indiquer une case qui n'existe pas
# ou une "bille".
#
# Un emplacement vide est une bille contenant la propriété const.EMPTY ! (Se rappeler que None ne
# désigne pas une case vide mais une "case inexistante").
#

def type_plateau(plateau: list[list[dict[str, str] | None]]) -> bool:
    """
    Permet de vérifier que le paramètre correspond à un plateau.
    Renvoie True si c'est le cas, False sinon.

    :param plateau: Objet qu'on veut tester
    :return: True s'il correspond à un plateau, False sinon
    """
    if type(plateau) is not list:
        return False
    wrong = "Erreur !"
    if len(plateau) == 0:
        return False
    if type(plateau[0]) is not list:
        return False
    n_c = len(plateau[0])
    if next((wrong for line in plateau if type(line) is not list or len(line) != n_c), True) == wrong:
        return False
    if next((wrong for line in plateau for c in line if c is not None and not type_bille(c)), True) == wrong:
        return False
    return True

def construirePlateauAnglais()->list:
    """
    Construit un tableau de type anglais

    :return: Un plateau de type anglais
    """
    nbLigne = 7
    nbcol = nbLigne
    plateau = []
    for ligne in range(nbLigne):
        rangee = []
        if ligne in (0,1,nbLigne-2,nbLigne-1):
            for i in range(nbcol):
                if i in (0,1,nbcol-2,nbcol-1):
                    rangee.append(None)
                else:
                    rangee.append({CONST.PROPERTY: CONST.PEG})
        else:
            for i in range(nbcol):
                if ligne == int(nbLigne/2) and i == int(nbcol/2):
                    rangee.append({CONST.PROPERTY: CONST.EMPTY})
                else:
                    rangee.append({CONST.PROPERTY: CONST.PEG})
        plateau.append(rangee)
    return plateau

def construirePlateauAllemand()->list:
    """
    Construit un tableau de type allemand

    :return: Un plateau de type allemand
    """
    nbLigne = 9
    nbcol = nbLigne
    plateau = []
    for ligne in range(nbLigne):
        rangee = []
        if ligne in (0,1,2,nbLigne-3,nbLigne-2,nbLigne-1):
            for i in range(nbcol):
                if i in (0,1,2,nbcol-3,nbcol-2,nbcol-1):
                    rangee.append(None)
                else:
                    rangee.append({CONST.PROPERTY: CONST.PEG})
        else:
            for i in range(nbcol):
                if ligne == int(nbLigne/2) and i == int(nbcol/2):
                    rangee.append({CONST.PROPERTY: CONST.EMPTY})
                else:
                    rangee.append({CONST.PROPERTY: CONST.PEG})
        plateau.append(rangee)
    return plateau

def construirePlateauEurope()->list:
    """
    Construit un tableau de type europe

    :return: Un plateau de type europe
    """
    nbLigne = 7
    nbcol = nbLigne
    plateau = []
    for ligne in range(nbLigne):
        rangee = []
        if ligne in (0,nbLigne-1):
            for i in range(nbcol):
                if i in (0,1,nbcol-2,nbcol-1):
                    rangee.append(None)
                else:
                    rangee.append({CONST.PROPERTY: CONST.PEG})
        elif ligne in (1,nbLigne-2):
            for i in range(nbcol):
                if i in (0,nbcol-1):
                    rangee.append(None)
                else:
                    rangee.append({CONST.PROPERTY: CONST.PEG})
        else:
            for i in range(nbcol):
                if ligne == 2 and i == 3:
                    rangee.append({CONST.PROPERTY: CONST.EMPTY})
                else:
                    rangee.append({CONST.PROPERTY: CONST.PEG})
        plateau.append(rangee)
    return plateau

def construirePlateauAsymetrique()->list:
    """
    Construit un tableau de type asymetrique

    :return: Un plateau de type asymetrique
    """
    nbLigne = 8
    nbcol = nbLigne
    plateau = []
    for ligne in range(nbLigne):
        rangee = []
        if ligne in (0,1,2,3,nbLigne-2,nbLigne-1):
            for i in range(nbcol):
                if i in (0,1,nbcol-3,nbcol-2,nbcol-1):
                    rangee.append(None)
                else:
                    rangee.append({CONST.PROPERTY: CONST.PEG})
        else:
            for i in range(nbcol):
                if ligne == 3 and i == 4:
                    rangee.append({CONST.PROPERTY: CONST.EMPTY})
                else:
                    rangee.append({CONST.PROPERTY: CONST.PEG})
        plateau.append(rangee)
    return plateau

def construirePlateauDiamant()->list:
    """
    Construit un tableau de type diamant

    :return: Un plateau de type diamant
    """
    nbLigne = 9
    nbcol = nbLigne
    plateau = []
    for ligne in range(nbLigne):
        rangee = []
        if ligne in (0,nbLigne-1):
            for i in range(nbcol):
                if i in (0,1,2,3,nbcol-4,nbcol-3,nbcol-2,nbcol-1):
                    rangee.append(None)
                else:
                    rangee.append({CONST.PROPERTY: CONST.PEG})
        elif ligne in (1,nbLigne-2):
            for i in range(nbcol):
                if i in (0,1,2,nbcol-3,nbcol-2,nbcol-1):
                    rangee.append(None)
                else:
                    rangee.append({CONST.PROPERTY: CONST.PEG})
        elif ligne in (2,nbLigne-3):
            for i in range(nbcol):
                if i in (0,1,nbcol-2,nbcol-1):
                    rangee.append(None)
                else:
                    rangee.append({CONST.PROPERTY: CONST.PEG})
        elif ligne in (3,nbLigne-4):
            for i in range(nbcol):
                if i in (0,nbcol-1):
                    rangee.append(None)
                else:
                    rangee.append({CONST.PROPERTY: CONST.PEG})
        else:
            for i in range(nbcol):
                if ligne == int(nbLigne/2) and i == int(nbcol/2):
                    rangee.append({CONST.PROPERTY: CONST.EMPTY})
                else:
                    rangee.append({CONST.PROPERTY: CONST.PEG})
        plateau.append(rangee)
    return plateau

def getDimensionsPlateau(plateau: list)-> tuple:
    """
    Renvoie les dimension d'un plateau mis en paramètre

    :param plateau: un plateau de jeu
    :return: les dimension du plateau sous forme de tuple
    :raise TypeError: si le paramètre n'est pas un plateau
    """
    if not type_plateau(plateau):
        raise TypeError("getDimensionsPlateau : le paramètre n’est pas un plateau ")
    return (len(plateau),len(plateau[0]))

def verifierPositionPlateau(plateau: list, position: dict)-> bool:

    if not type_plateau(plateau):
        raise TypeError("verifierPositionPlateau : le premier paramètre n’est pas un plateau")
    taillePlateau = getDimensionsPlateau(plateau)
    line = position[CONST.NLINE]
    col = position[CONST.NCOL]
    res = False
    if line < taillePlateau[0] and col < taillePlateau[1] and line >= 0 and col >= 0:
        if not (plateau[line][col] is None):
            res = True
    return res

def getPropertyPlateau(plateau:list, position:dict)->str:
    if not verifierPositionPlateau(plateau, position):
        raise ValueError("getPropertyPlateau : La position est en dehors du plateau")
    ligne = position[CONST.NLINE]
    colonne = position[CONST.NCOL]
    return plateau[ligne][colonne][CONST.PROPERTY]