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

def verifierPositionPlateau(plateau:list, position:dict)-> bool:
    """
    Vérifie que la position existe sur le plateau
    :param plateau: un plateau de jeu
    :param position: une position en format dict
    :return: True ou False
    """
    if not type_plateau(plateau):
        raise TypeError("verifierPositionPlateau : le premier paramètre n’est pas un plateau")
    taillePlateau = getDimensionsPlateau(plateau)
    ligne = position[CONST.NLINE]
    colonne = position[CONST.NCOL]
    positionExiste = False
    if ligne < taillePlateau[0] and colonne < taillePlateau[1] and ligne >= 0 and colonne >= 0:
        if not (plateau[ligne][colonne] is None):
            positionExiste = True
    return positionExiste

def getPropertyPlateau(plateau:list,position:dict)->str:
    """
    Retourne la propriete d'une bille a une position dans un plateau, sinon renvoie une  erreur
    :param plateau: le plateau d'une jeu
    :param position: la position de la bille
    :return: la propriete de la bille
    """
    if verifierPositionPlateau(plateau,position) is True :
        ligne = position[CONST.NLINE]
        colonne = position[CONST.NCOL]
        return plateau[ligne][colonne][CONST.PROPERTY]
    else:
        raise ValueError("Plateau non valide")

def afficherPlateau(plateau:list)->None:
    """
    Affiche un tableau de solitaire dans la console
    """
    alphabet = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
    compte = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26]
    ligne = len(plateau)
    colonne = len(plateau[0])
    for i in range(ligne):
        print(alphabet[i],end="  ")
        for j in range(colonne):
            if plateau[i][j] == None:
                if j == colonne-1:
                    print(" ")
                else:
                    print(" ",end = "  ")
            else:
                if plateau[i][j] == {'Propriété': 'Bille'}:
                    if j == colonne-1:
                        print("O")
                    else:
                        print("O",end = "  ")
                else:
                    print(".",end = "  ")
    print(" ",end="  ")
    for k in range(colonne):
        print(compte[k],end = "  ")
    return None

def getBillePlateau(plateau:list, position:dict)-> dict:
    """
    Récupère la bille à la position donnée

    :param plateau: un plateau de jeu
    :param position: une position sur le plateau
    :return: le dictionnaire de la bille
    :raise TypeError: le paramètre n'est pas un tableau
    :raise TypeError: le paramètre n'est pas une position
    :raise ValueError: La position est en dehors du plateau
    :raise ValueError: Il n’y pas de bille en position donnée
    """
    if not type_plateau(plateau):
        raise TypeError("getBillePlateau: le paramètre n'est pas un tableau")
    if not type_position(position):
        raise TypeError("getBillePlateau: le paramètre n'est pas une position")
    if not verifierPositionPlateau(plateau,position):
        raise ValueError("getBillePlateau : La position est en dehors du plateau")
    positionTuple = positionToTuple(position)
    bille = plateau[positionTuple[0]][positionTuple[1]]
    if bille [CONST.PROPERTY] == CONST.EMPTY:
        raise ValueError(" getBillePlateau : Il n’y pas de bille en position donnée")
    return bille

def setBillePlateau(plateau:list,position:dict,bille:dict)-> dict:
    """
    Place la bille sur le plateau à la position donnée

    :param plateau: un plateau de jeu
    :param position: une position sur le plateau
    :param bille: une bille du plateau
    :return: le dictionnaire de la bille
    :raise TypeError: le paramètre n'est pas un tableau
    :raise TypeError: le paramètre n'est pas une position
    :raise ValueError: La position est en dehors du plateau
    """
    if not type_plateau(plateau):
        raise TypeError("setBillePlateau: le paramètre n'est pas un tableau")
    if not type_position(position):
        raise TypeError("setBillePlateau: le paramètre n'est pas une position")
    positionTuple = positionToTuple(position)
    ancienneBille = plateau[positionTuple[0]][positionTuple[1]]
    if not verifierPositionPlateau(plateau,position):
        if position[CONST.PROPERTY] == CONST.EMPTY:
            ancienneBille = bille
        else:
            raise ValueError("setBillePlateau : La position est en dehors du plateau")
    ancienneBille[CONST.PROPERTY] = bille[CONST.PROPERTY]
    return ancienneBille

def isBillePlateau(plateau: list, position: dict)-> bool:
    """
    Vérifie que la position est une bille

    :param plateau: un plateau de jeu
    :param position: une position sur le plateau
    :return: True ou False
    :raise TypeError: le paramètre n'est pas un tableau
    :raise TypeError: le paramètre n'est pas une position
    :raise ValueError: La position est en dehors du plateau
    """
    if not type_plateau(plateau):
        raise TypeError("isBillePlateau: le paramètre n'est pas un tableau")
    if not type_position(position):
        raise TypeError("isBillePlateau: le paramètre n'est pas une position")
    aBille = False
    positionTuple = positionToTuple(position)
    bille = plateau[positionTuple[0]][positionTuple[1]]
    if bille[CONST.PROPERTY] != CONST.EMPTY:
        aBille = True
    return aBille

def isPositionVidePlateau(plateau: list, position: dict)-> bool:
    """
    Vérifie si la position est vide

    :param plateau: un plateau de jeu
    :param position: une position sur le plateau
    :return: True ou False
    :raise TypeError: le paramètre n'est pas un tableau
    :raise TypeError: le paramètre n'est pas une position
    :raise ValueError: La position est en dehors du plateau
    """
    if not type_plateau(plateau):
        raise TypeError("isPositionVidePlateau: le paramètre n'est pas un tableau")
    if not type_position(position):
        raise TypeError("isPositionVidePlateau: le paramètre n'est pas une position")
    if not verifierPositionPlateau(plateau,position):
        raise ValueError("isPositionVidePlateau: La position est en dehors du plateau")
    contientBilleVide = False
    positionTuple = positionToTuple(position)
    bille = plateau[positionTuple[0]][positionTuple[1]]
    if bille[CONST.PROPERTY] == CONST.EMPTY:
        contientBilleVide = True
    return contientBilleVide

def viderPositionPlateau(plateau: list, position: dict)-> None:
    """
    Vide le contenu de la position

    :param plateau: un plateau de jeu
    :param position: une position sur le plateau
    :return: None
    :raise TypeError: le paramètre n'est pas un tableau
    :raise TypeError: le paramètre n'est pas une position
    :raise ValueError: La position est en dehors du plateau
    """
    if not type_plateau(plateau):
        raise TypeError("viderPositionPlateau: le paramètre n'est pas un tableau")
    if not type_position(position):
        raise TypeError("viderPositionPlateau: le paramètre n'est pas une position")
    if not verifierPositionPlateau(plateau,position):
        raise ValueError("viderPositionPlateau: La position est en dehors du plateau")
    positionTuple = positionToTuple(position)
    bille = plateau[positionTuple[0]][positionTuple[1]]
    bille[CONST.PROPERTY] = CONST.EMPTY
    return None


def getDeplacementPlateau(plateau: list, positionSource: dict, positionDest: dict) -> dict:
    """
    Vérifie si un deplacement et possible et le renvoi si possible
    :param plateau: le plateau d'un jeu
    :param positionSource: la position de la bille a deplacer
    :param positionDest: la position ou la bille va se deplacer
    :return dict: le dictionnaire du deplacement
    """
    tuplePosSource = positionToTuple(positionSource)
    tuplePosDest = positionToTuple(positionDest)
    posSourceContientBille = False
    posDestContientPasBille = False
    posSurMemeLigne = False
    posSurMemeColonne = False
    uneCaseSepare = False
    listePosASupprimer = []
    deplacement = None
    nbBilleAretirer = 0
    billeRetire = False
    if getPropertyPlateau(plateau, positionSource) != CONST.EMPTY:
        posSourceContientBille = True
    if isPositionVidePlateau(plateau, positionDest):
        posDestContientPasBille = True
    if tuplePosSource[0] == tuplePosDest[0]:
        posSurMemeLigne = True
        nbBilleAretirer = abs((tuplePosDest[1] - tuplePosSource[1]) / 2)
    if tuplePosSource[1] == tuplePosDest[1]:
        posSurMemeColonne = True
        nbBilleAretirer = abs((tuplePosDest[0] - tuplePosSource[0]) / 2)
    if (posSurMemeLigne or posSurMemeColonne) and posDestContientPasBille and posSourceContientBille:
        # 1 bille à retirer
        if plateau[tuplePosSource[0]][tuplePosSource[1]][CONST.PROPERTY] != CONST.EMPTY and nbBilleAretirer == 1.0:
            if plateau[tuplePosSource[0]][tuplePosSource[1]][CONST.PROPERTY] != CONST.EMPTY:
                billeAretirerLigne = int((tuplePosSource[0] + tuplePosDest[0]) / 2)
                billeaRetirerColonne = int((tuplePosSource[1] + tuplePosDest[1]) / 2)
                positionBilleaRetirer = {CONST.NLINE: billeAretirerLigne, CONST.NCOL: billeaRetirerColonne}
                if getPropertyPlateau(plateau, positionBilleaRetirer) != CONST.EMPTY:
                    listePosASupprimer.append(construireCouple(positionBilleaRetirer, getBillePlateau(plateau, positionBilleaRetirer)))
                    deplacement = construireDeplacement(construireCouple(positionSource, getBillePlateau(plateau, positionSource)), positionDest,listePosASupprimer)
        # 2 billes a retirer
        elif (plateau[tuplePosSource[0]][tuplePosSource[1]][CONST.PROPERTY] == CONST.TWO or plateau[tuplePosSource[0]][tuplePosSource[1]][CONST.PROPERTY] == CONST.THREE) and nbBilleAretirer == 1.5:
            billeAretirerLigne = int((tuplePosSource[0] + tuplePosDest[0]) // 2)
            billeaRetirerColonne = int((tuplePosSource[1] + tuplePosDest[1]) // 2)
            if posSurMemeLigne:
                billeAretirerLigne2 = int((tuplePosSource[0] + tuplePosDest[0]) // 2)
                billeaRetirerColonne2 = int((tuplePosSource[1] + tuplePosDest[1]) // 2 + 1)
            elif posSurMemeColonne:
                billeAretirerLigne2 = int((tuplePosSource[0] + tuplePosDest[0]) // 2 + 1)
                billeaRetirerColonne2 = int((tuplePosSource[1] + tuplePosDest[1]) // 2)
            positionBilleaRetirer = {CONST.NLINE: billeAretirerLigne, CONST.NCOL: billeaRetirerColonne}
            positionBilleaRetirer2 = {CONST.NLINE: billeAretirerLigne2, CONST.NCOL: billeaRetirerColonne2}
            if getPropertyPlateau(plateau, positionBilleaRetirer) != CONST.EMPTY:
                listePosASupprimer.append(construireCouple(positionBilleaRetirer, getBillePlateau(plateau, positionBilleaRetirer)))
                billeRetire = True
            if getPropertyPlateau(plateau, positionBilleaRetirer2) != CONST.EMPTY:
                listePosASupprimer.append(construireCouple(positionBilleaRetirer2, getBillePlateau(plateau, positionBilleaRetirer2)))
                billeRetire = True
            if billeRetire:
                deplacement = construireDeplacement(construireCouple(positionSource, getBillePlateau(plateau, positionSource)), positionDest,listePosASupprimer)
        # si 3 billles a retirer
        elif plateau[tuplePosSource[0]][tuplePosSource[1]][CONST.PROPERTY] == CONST.THREE and nbBilleAretirer == 2.0:
            billeAretirerLigne = int((tuplePosSource[0] + tuplePosDest[0]) // 2)
            billeaRetirerColonne = int((tuplePosSource[1] + tuplePosDest[1]) // 2)
            if posSurMemeLigne:
                billeAretirerLigne2 = int((tuplePosSource[0] + tuplePosDest[0]) // 2)
                billeaRetirerColonne2 = int((tuplePosSource[1] + tuplePosDest[1]) // 2 + 1)
                billeAretirerLigne3 = int((tuplePosSource[0] + tuplePosDest[0]) // 2)
                billeaRetirerColonne3 = int((tuplePosSource[1] + tuplePosDest[1]) // 2 - 1)
            if posSurMemeColonne:
                billeAretirerLigne2 = int((tuplePosSource[0] + tuplePosDest[0]) // 2 + 1)
                billeaRetirerColonne2 = int((tuplePosSource[1] + tuplePosDest[1]) // 2)
                billeAretirerLigne3 = int((tuplePosSource[0] + tuplePosDest[0]) // 2 - 1)
                billeaRetirerColonne3 = int((tuplePosSource[1] + tuplePosDest[1]) // 2)
            positionBilleaRetirer = {CONST.NLINE: billeAretirerLigne, CONST.NCOL: billeaRetirerColonne}
            positionBilleaRetirer2 = {CONST.NLINE: billeAretirerLigne2, CONST.NCOL: billeaRetirerColonne2}
            positionBilleaRetirer3 = {CONST.NLINE: billeAretirerLigne3, CONST.NCOL: billeaRetirerColonne3}
            if getPropertyPlateau(plateau, positionBilleaRetirer) != CONST.EMPTY:
                listePosASupprimer.append(construireCouple(positionBilleaRetirer, getBillePlateau(plateau, positionBilleaRetirer)))
                billeRetire = True
            if getPropertyPlateau(plateau, positionBilleaRetirer2) != CONST.EMPTY:
                listePosASupprimer.append(construireCouple(positionBilleaRetirer2, getBillePlateau(plateau, positionBilleaRetirer2)))
                billeRetire = True
            if getPropertyPlateau(plateau, positionBilleaRetirer3) != CONST.EMPTY:
                listePosASupprimer.append(construireCouple(positionBilleaRetirer3, getBillePlateau(plateau, positionBilleaRetirer3)))
                billeRetire = True
            if billeRetire:
                deplacement = construireDeplacement(construireCouple(positionSource, getBillePlateau(plateau, positionSource)), positionDest,listePosASupprimer)
    for elt in listePosASupprimer:
        if getPropertyPlateau(plateau, {CONST.NLINE: elt[0][0],CONST.NCOL: elt[0][1]}) == CONST.HORIZONTAL or getPropertyPlateau(plateau, {CONST.NLINE: elt[0][0], CONST.NCOL: elt[0][1]}) == CONST.BOTH:
            if plateau[elt[0][0]][elt[0][1] + 1] is not None and plateau[elt[0][0]][elt[0][1] + 1][CONST.PROPERTY] != CONST.EMPTY:
                if construireCouple({CONST.NLINE: elt[0][0], CONST.NCOL: elt[0][1] + 1}, getBillePlateau(plateau, {
                    CONST.NLINE: elt[0][0], CONST.NCOL: elt[0][1] + 1})) not in listePosASupprimer:
                    listePosASupprimer.append(construireCouple({CONST.NLINE: elt[0][0], CONST.NCOL: elt[0][1] + 1},getBillePlateau(plateau, {CONST.NLINE: elt[0][0],CONST.NCOL: elt[0][1] + 1})))
            if {CONST.NLINE: elt[0][0], CONST.NCOL: elt[0][1] + 1} == positionDest:
                if construireCouple({CONST.NLINE: elt[0][0], CONST.NCOL: elt[0][1] + 1},getBillePlateau(plateau, positionSource)) not in listePosASupprimer:
                    listePosASupprimer.append(construireCouple({CONST.NLINE: elt[0][0], CONST.NCOL: elt[0][1] + 1},getBillePlateau(plateau, positionSource)))
            if plateau[elt[0][0]][elt[0][1] - 1] is not None and plateau[elt[0][0]][elt[0][1] - 1][CONST.PROPERTY] != CONST.EMPTY:
                if construireCouple({CONST.NLINE: elt[0][0], CONST.NCOL: elt[0][1] - 1}, getBillePlateau(plateau, {
                    CONST.NLINE: elt[0][0], CONST.NCOL: elt[0][1] - 1})) not in listePosASupprimer:
                    listePosASupprimer.append(construireCouple({CONST.NLINE: elt[0][0], CONST.NCOL: elt[0][1] - 1},getBillePlateau(plateau, {CONST.NLINE: elt[0][0],CONST.NCOL: elt[0][1] - 1})))
            if {CONST.NLINE: elt[0][0], CONST.NCOL: elt[0][1] - 1} == positionDest:
                if construireCouple({CONST.NLINE: elt[0][0], CONST.NCOL: elt[0][1] - 1},getBillePlateau(plateau, positionSource)) not in listePosASupprimer:
                    listePosASupprimer.append(construireCouple({CONST.NLINE: elt[0][0], CONST.NCOL: elt[0][1] - 1},getBillePlateau(plateau, positionSource)))
        if getPropertyPlateau(plateau,{CONST.NLINE: elt[0][0], CONST.NCOL: elt[0][1]}) == CONST.VERTICAL or getPropertyPlateau(plateau, {CONST.NLINE: elt[0][0], CONST.NCOL: elt[0][1]}) == CONST.BOTH:
            if plateau[elt[0][0] + 1][elt[0][1]] is not None and plateau[elt[0][0] + 1][elt[0][1]][CONST.PROPERTY] != CONST.EMPTY:
                if construireCouple({CONST.NLINE: elt[0][0] + 1, CONST.NCOL: elt[0][1]}, getBillePlateau(plateau, {
                    CONST.NLINE: elt[0][0] + 1, CONST.NCOL: elt[0][1]})) not in listePosASupprimer:
                    listePosASupprimer.append(construireCouple({CONST.NLINE: elt[0][0] + 1, CONST.NCOL: elt[0][1]},getBillePlateau(plateau, {CONST.NLINE: elt[0][0] + 1,CONST.NCOL: elt[0][1]})))
            if {CONST.NLINE: elt[0][0] + 1, CONST.NCOL: elt[0][1]} == positionDest:
                if construireCouple({CONST.NLINE: elt[0][0] + 1, CONST.NCOL: elt[0][1]},getBillePlateau(plateau, positionSource)) not in listePosASupprimer:
                    listePosASupprimer.append(construireCouple({CONST.NLINE: elt[0][0] + 1, CONST.NCOL: elt[0][1]},getBillePlateau(plateau, positionSource)))
            if plateau[elt[0][0] - 1][elt[0][1]] is not None and plateau[elt[0][0] - 1][elt[0][1]][CONST.PROPERTY] != CONST.EMPTY:
                if construireCouple({CONST.NLINE: elt[0][0] - 1, CONST.NCOL: elt[0][1]}, getBillePlateau(plateau, {
                    CONST.NLINE: elt[0][0] - 1, CONST.NCOL: elt[0][1]})) not in listePosASupprimer:
                    listePosASupprimer.append(construireCouple({CONST.NLINE: elt[0][0] - 1, CONST.NCOL: elt[0][1]},getBillePlateau(plateau, {CONST.NLINE: elt[0][0] - 1,CONST.NCOL: elt[0][1]})))
            if {CONST.NLINE: elt[0][0] - 1, CONST.NCOL: elt[0][1]} == positionDest:
                if construireCouple({CONST.NLINE: elt[0][0] - 1, CONST.NCOL: elt[0][1]},getBillePlateau(plateau, positionSource)) not in listePosASupprimer:
                    listePosASupprimer.append(construireCouple({CONST.NLINE: elt[0][0] - 1, CONST.NCOL: elt[0][1]},getBillePlateau(plateau, positionSource)))
        deplacement = construireDeplacement(construireCouple(positionSource, getBillePlateau(plateau, positionSource)), positionDest,listePosASupprimer)
    return deplacement

def appliquerDeplacementPlateau(plateau:list, deplacement: dict)-> None:
    """
    Applique le déplacement mis en paramètre sur le plateau
    :param plateau: un plateau de jeu
    :param deplacement: le déplacement d'une bille sous format dict
    :return: None
    """
    viderPositionPlateau(plateau,tupleToPosition(deplacement[CONST.DST]))
    setBillePlateau(plateau, tupleToPosition(deplacement[CONST.DST]),getBillePlateau(plateau, tupleToPosition(deplacement[CONST.SRC][0])))
    viderPositionPlateau(plateau, tupleToPosition(deplacement[CONST.SRC][0]))
    for i in range(len(deplacement[CONST.RM_LST])):
        viderPositionPlateau(plateau, tupleToPosition(deplacement[CONST.RM_LST][i][0]))
    return None

def annulerDeplacementPlateau(plateau:list[list[dict[str, str]]], deplacement:dict)->None:

    listeSupprimer = deplacement[CONST.RM_LST]
    posSupprimer = getListePositionsASupprimerDeplacement(deplacement)
    if listeSupprimer[len(listeSupprimer)-1][1] == 'Bille':
        setBillePlateau(plateau, posSupprimer[len(posSupprimer)-1], construireBille(CONST.PEG))
    if listeSupprimer[len(listeSupprimer)-1][1] == 'Deux':
        setBillePlateau(plateau, posSupprimer[len(posSupprimer)-1], construireBille(CONST.TWO))
    if listeSupprimer[len(listeSupprimer)-1][1] == 'Trois':
        setBillePlateau(plateau, posSupprimer[len(posSupprimer)-1], construireBille(CONST.THREE))
    if listeSupprimer[len(listeSupprimer)-1][1] == 'Horizontal':
        setBillePlateau(plateau, posSupprimer[len(posSupprimer)-1], construireBille(CONST.HORIZONTAL))
    if listeSupprimer[len(listeSupprimer)-1][1] == 'Vertical':
        setBillePlateau(plateau, posSupprimer[len(posSupprimer)-1], construireBille(CONST.VERTICAL))
    if listeSupprimer[len(listeSupprimer)-1][1] == 'Horizontal|Vertical':
        setBillePlateau(plateau, posSupprimer[len(posSupprimer)-1], construireBille(CONST.BOTH))

    if len(listeSupprimer)>=2:
        if listeSupprimer[len(listeSupprimer)-2][1] == 'Bille':
            setBillePlateau(plateau, posSupprimer[len(posSupprimer)-2], construireBille(CONST.PEG))
        if listeSupprimer[len(listeSupprimer)-2][1] == 'Deux':
            setBillePlateau(plateau, posSupprimer[len(posSupprimer)-2], construireBille(CONST.TWO))
        if listeSupprimer[len(listeSupprimer)-2][1] == 'Trois':
            setBillePlateau(plateau, posSupprimer[len(posSupprimer)-2], construireBille(CONST.THREE))
        if listeSupprimer[len(listeSupprimer)-2][1] == 'Horizontal':
            setBillePlateau(plateau, posSupprimer[len(posSupprimer)-2], construireBille(CONST.HORIZONTAL))
        if listeSupprimer[len(listeSupprimer)-2][1] == 'Vertical':
            setBillePlateau(plateau, posSupprimer[len(posSupprimer)-2], construireBille(CONST.VERTICAL))
        if listeSupprimer[len(listeSupprimer)-2][1] == 'Horizontal|Vertical':
            setBillePlateau(plateau, posSupprimer[len(posSupprimer)-2], construireBille(CONST.BOTH))

    if len(listeSupprimer)>=3:
        if listeSupprimer[len(listeSupprimer)-3][1] == 'Bille':
            setBillePlateau(plateau, posSupprimer[len(posSupprimer)-3], construireBille(CONST.PEG))
        if listeSupprimer[len(listeSupprimer)-3][1] == 'Deux':
            setBillePlateau(plateau, posSupprimer[len(posSupprimer)-3], construireBille(CONST.TWO))
        if listeSupprimer[len(listeSupprimer)-3][1] == 'Trois':
            setBillePlateau(plateau, posSupprimer[len(posSupprimer)-3], construireBille(CONST.THREE))
        if listeSupprimer[len(listeSupprimer)-3][1] == 'Horizontal':
            setBillePlateau(plateau, posSupprimer[len(posSupprimer) - 3], construireBille(CONST.HORIZONTAL))
        if listeSupprimer[len(listeSupprimer)-3][1] == 'Vertical':
            setBillePlateau(plateau, posSupprimer[len(posSupprimer) - 3], construireBille(CONST.VERTICAL))
        if listeSupprimer[len(listeSupprimer)-3][1] == 'Horizontal|Vertical':
            setBillePlateau(plateau, posSupprimer[len(posSupprimer) - 3], construireBille(CONST.BOTH))

    posDest = getDestinationPositionDeplacement(deplacement)
    viderPositionPlateau(plateau, posDest)
    posSource = getSourcePositionDeplacement(deplacement)
    billeSource = deplacement[CONST.SRC][1]
    if billeSource == 'Bille':
        setBillePlateau(plateau, posSource, construireBille(CONST.PEG))
    if billeSource == 'Deux':
        setBillePlateau(plateau, posSource, construireBille(CONST.TWO))
    if billeSource == 'Trois':
        setBillePlateau(plateau, posSource, construireBille(CONST.THREE))
    if billeSource == 'Horizontal':
        setBillePlateau(plateau, posSource, construireBille(CONST.HORIZONTAL))
    if billeSource == 'Vertical':
        setBillePlateau(plateau, posSource, construireBille(CONST.VERTICAL))
    if billeSource == 'Horizontal|Vertical':
        setBillePlateau(plateau, posSource, construireBille(CONST.BOTH))
    return None

def chercherDeplacementsPlateau(plateau:list)->list:
    """
    Cherche tous les deplacements du plateau et en retourne une liste
    :param plateau: le plateau d'un jeu
    :return list: la liste de position (en tuple)
    """
    nbLignePlateau = len(plateau)
    nbColonnePlateau = len(plateau[0])
    listeDeplacementPlateau = []
    listeTest = []
    for i in range(nbLignePlateau):
        for j in range(nbColonnePlateau):
            if plateau[i][j] is not None :
                propriete = getPropertyPlateau(plateau,tupleToPosition((i,j)))
                if propriete != CONST.EMPTY:
                    if (i+2 < nbLignePlateau) and (i+2>=0) and (plateau[i+2][j] is not None) and (plateau[i+2][j][CONST.PROPERTY] == CONST.EMPTY):
                        listeTest.append(getDeplacementPlateau(plateau, tupleToPosition((i,j)), tupleToPosition((i+2,j))))
                    if i - 2 < nbLignePlateau and i - 2 >= 0 and plateau[i-2][j] is not None and plateau[i-2][j][CONST.PROPERTY] == CONST.EMPTY:
                        listeTest.append(getDeplacementPlateau(plateau, tupleToPosition((i,j)), tupleToPosition((i-2,j))))
                    if j + 2 < nbColonnePlateau and j + 2 >= 0 and plateau[i][j+2] is not None and plateau[i][j+2][CONST.PROPERTY] == CONST.EMPTY:
                        listeTest.append(getDeplacementPlateau(plateau, tupleToPosition((i,j)), tupleToPosition((i,j+2))))
                    if j - 2 < nbLignePlateau and j - 2 >= 0 and plateau[i][j-2] is not None and plateau[i][j-2][CONST.PROPERTY] == CONST.EMPTY:
                        listeTest.append(getDeplacementPlateau(plateau,tupleToPosition((i,j)), tupleToPosition((i,j-2))))
                if propriete == CONST.TWO or propriete == CONST.THREE:
                    if (i+3 < nbLignePlateau) and (i+3>=0) and (plateau[i+3][j] is not None) and (plateau[i+3][j][CONST.PROPERTY] == CONST.EMPTY):
                        listeTest.append(getDeplacementPlateau(plateau, tupleToPosition((i,j)), tupleToPosition((i+3,j))))
                    if i - 3 < nbLignePlateau and i - 3 >= 0 and plateau[i-3][j] is not None and plateau[i-3][j][CONST.PROPERTY] == CONST.EMPTY:
                        listeTest.append(getDeplacementPlateau(plateau, tupleToPosition((i,j)), tupleToPosition((i-3,j))))
                    if j + 3 < nbColonnePlateau and j + 3 >= 0 and plateau[i][j+3] is not None and plateau[i][j+3][CONST.PROPERTY] == CONST.EMPTY:
                        listeTest.append(getDeplacementPlateau(plateau, tupleToPosition((i,j)), tupleToPosition((i,j+3))))
                    if j - 3 < nbLignePlateau and j -3 >= 0 and plateau[i][j-3] is not None and plateau[i][j-3][CONST.PROPERTY] == CONST.EMPTY:
                        listeTest.append(getDeplacementPlateau(plateau,tupleToPosition((i,j)), tupleToPosition((i,j-3))))
                if propriete == CONST.TWO or propriete == CONST.THREE:
                    if (i + 4 < nbLignePlateau) and (i + 4 >= 0) and (plateau[i + 4][j] is not None) and (plateau[i + 4][j][CONST.PROPERTY] == CONST.EMPTY):
                        listeTest.append(getDeplacementPlateau(plateau, tupleToPosition((i, j)), tupleToPosition((i + 4, j))))
                    if i - 4 < nbLignePlateau and i - 4 >= 0 and plateau[i - 4][j] is not None and (plateau[i - 4][j][CONST.PROPERTY] == CONST.EMPTY):
                       listeTest.append(getDeplacementPlateau(plateau, tupleToPosition((i, j)), tupleToPosition((i - 4, j))))
                    if j + 4 < nbColonnePlateau and j + 4 >= 0 and plateau[i][j + 4] is not None and plateau[i][j + 4][CONST.PROPERTY] == CONST.EMPTY:
                        listeTest.append(getDeplacementPlateau(plateau, tupleToPosition((i, j)), tupleToPosition((i, j + 4))))
                    if j - 4 < nbLignePlateau and j - 4 >= 0 and plateau[i][j - 4] is not None and plateau[i][j - 4][CONST.PROPERTY] == CONST.EMPTY:
                        listeTest.append(getDeplacementPlateau(plateau, tupleToPosition((i, j)), tupleToPosition((i, j - 4))))
                for elt in listeTest:
                    if elt is not None and elt not in listeDeplacementPlateau:
                        listeDeplacementPlateau.append(elt)
    return listeDeplacementPlateau

def getScorePlateau(plateau: list, centre: dict[str,int])-> int:
    if not type_plateau(plateau):
        raise TypeError("getScorePlateau : le premier paramètre n’est pas un plateau")
    if not type_position(centre):
        raise TypeError("getScorePlateau : le second paramètre n’est pas une position")
    nbLignePlateau = getDimensionsPlateau(plateau)[0]
    nbColonnePlateau = getDimensionsPlateau(plateau)[1]
    score = 0
    for i in range(nbLignePlateau):
        for j in range(nbColonnePlateau):
            position = plateau[i][j]
            if position is not None and isBillePlateau(plateau, tupleToPosition((i, j))):
                score = score + abs(positionToTuple(centre)[0] - i) + abs(positionToTuple(centre)[1] - j)
    return score

def getPositionBillesPlateau(plateau:list)-> list:
    if not type_plateau(plateau):
        raise TypeError("getPositionBillesPlateau : le paramètre n’est pas un plateau")
    listePos = []
    for i in range(len(plateau)):
        for j in range(len(plateau[0])):
            if plateau[i][j] is not None:
                if plateau[i][j][CONST.PROPERTY] != CONST.EMPTY:
                    listePos.append((i, j))
    return listePos

def modifierPropertyPlateau(plateau: list, listePosition: list, n: int, nouvellePropriete: str, voisins: bool) -> None:
    """
    Modifie la propriete d'une bille sur le plateau

    :param plateau: un plateau de jeu
    :param listePosistion: liste des positions de toutes les billes du plateau
    :param n: nombre de bille a inserer
    :param nouvellePropriete: nouvelle propriété a mettre
    :param voisins: booleen pour ne pas mettre de billes speciales cote a cote
    :return: None
    """
    nbBillesModifiees = 0
    while nbBillesModifiees < n and len(listePosition) > 0:
        dernierePosition = listePosition[-1]
        plateau[dernierePosition[0]][dernierePosition[1]][CONST.PROPERTY] = nouvellePropriete
        if voisins:
            if (dernierePosition[0] + 1, dernierePosition[1]) in listePosition:
                listePosition.remove((dernierePosition[0] + 1, dernierePosition[1]))
            if (dernierePosition[0] - 1, dernierePosition[1]) in listePosition:
                listePosition.remove((dernierePosition[0] - 1, dernierePosition[1]))
            if (dernierePosition[0], dernierePosition[1] + 1) in listePosition:
                listePosition.remove((dernierePosition[0], dernierePosition[1] + 1))
            if (dernierePosition[0], dernierePosition[1] - 1) in listePosition:
                listePosition.remove((dernierePosition[0], dernierePosition[1] - 1))
        del listePosition[-1]
        nbBillesModifiees += 1
    return None

def setModeAvancePlateau(plateau:list, mode:str, pourcentage:float)-> None:
    if not type_plateau(plateau):
        raise TypeError("setModeAvancePlateau : le premier paramètre n’est pas un plateau")
    if not 0<pourcentage<1:
        raise ValueError("setModeAvancePlateau : le troisième paramètre doit être un pourcentage compris entre 0 et 1 ")
    p = random()*pourcentage
    billesPlateau = getPositionBillesPlateau(plateau)
    shuffle(billesPlateau)
    n = round(len(billesPlateau)*p)
    if mode == CONST.ADVANCED_1_MODE:
        modifierPropertyPlateau(plateau,billesPlateau,round(2/3*n),CONST.TWO,True)
        modifierPropertyPlateau(plateau,billesPlateau, round(1/3 * n), CONST.THREE,True)
    if mode == CONST.ADVANCED_2_MODE:
        modifierPropertyPlateau(plateau,billesPlateau,round(2/5*n),CONST.HORIZONTAL,True)
        modifierPropertyPlateau(plateau,billesPlateau,round(2/5*n),CONST.VERTICAL, True)
        modifierPropertyPlateau(plateau,billesPlateau, round(1/5*n), CONST.BOTH,True)
    if mode == CONST.FULL_ADVANCED_MODE:
        modifierPropertyPlateau(plateau, billesPlateau, round(10/30* n), CONST.TWO, False)
        modifierPropertyPlateau(plateau, billesPlateau, round(5/30* n), CONST.THREE, False)
        modifierPropertyPlateau(plateau, billesPlateau, round(6/30 * n), CONST.HORIZONTAL, False)
        modifierPropertyPlateau(plateau, billesPlateau, round(6/30 * n), CONST.VERTICAL, False)
        modifierPropertyPlateau(plateau, billesPlateau, round(3/30 * n), CONST.BOTH, False)
    return None