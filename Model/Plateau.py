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
    """
    Vérifie que la position existe sur le plateau
    :param plateau: un plateau de jeu
    :param position: une position en format dict
    :return: True ou False
    """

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
    """
    Récupère la propriété d'un plateau
    :param plateau: un plateau de jeu
    :param position: une position en format dict
    :return: le nom du type de plateau
    """
    if not verifierPositionPlateau(plateau, position):
        raise ValueError("getPropertyPlateau : La position est en dehors du plateau")
    ligne = position[CONST.NLINE]
    colonne = position[CONST.NCOL]
    return plateau[ligne][colonne][CONST.PROPERTY]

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
def getDeplacementPlateau(plateau: list, positionSource: dict, positionDestination: dict)-> dict | None:
    """
    Retourne le déplacement correspondant si celui-ci est possible, sinon elle renvoie None

    :param plateau: le plateau de jeu
    :param positionSource: La position de départ
    :param positionDestination: La position d'arrivé
    :return: le déplacement où None
    """
    tuplePosSource = positionToTuple(positionSource)
    tuplePosDest = positionToTuple(positionDestination)
    posSourceContientBille = False
    posDestContientPasBille = False
    posSurMemeLigne = False
    posSurMemeColonne = False
    uneCaseSepare = False
    listeASupprimer = []
    nbBilleARetirer = 0
    deplacement = None
    if getPropertyPlateau(plateau,positionSource) != CONST.EMPTY:
        posSourceContientBille = True
    if isPositionVidePlateau(plateau, positionDestination):
        posDestContientPasBille = True
    if tuplePosSource[0] == tuplePosDest[0]:
        posSurMemeLigne = True
        nbBilleARetirer = abs((tuplePosDest[1] - tuplePosSource[1]) / 2)
    if tuplePosSource[1] == tuplePosDest[1]:
        posSurMemeColonne = True
        nbBilleARetirer = abs((tuplePosDest[0] - tuplePosSource[0]) / 2)
    if (posSurMemeLigne or posSurMemeColonne) and posDestContientPasBille and posSourceContientBille:
        if plateau[tuplePosSource[0]][tuplePosSource[1]][CONST.PROPERTY] != CONST.EMPTY:
            #retirer 1 bille
            if plateau[tuplePosSource[0]][tuplePosSource[1]][CONST.PROPERTY] == CONST.PEG and nbBilleARetirer == 1.0:
                billeARetirerLigne = int((tuplePosSource[0]+tuplePosDest[0])/2)
                billeARetirerColonne = int((tuplePosSource[1] + tuplePosDest[1]) / 2)
                positionBilleARetirer = {CONST.NLINE: billeARetirerLigne, CONST.NCOL: billeARetirerColonne}
                if getPropertyPlateau(plateau, positionBilleARetirer) != CONST.EMPTY:
                    listeASupprimer.append(construireCouple(positionBilleARetirer, getBillePlateau(plateau, positionBilleARetirer)))
                    deplacement = construireDeplacement(construireCouple(positionSource, getBillePlateau(plateau, positionSource)), positionDestination, listeASupprimer)
            #retirer 2 billes
            elif plateau[tuplePosSource[0]][tuplePosSource[1]][CONST.PROPERTY] == CONST.TWO:
                if tuplePosSource[0] == tuplePosDest[0]:
                    bille1ARetirerLigne = int((tuplePosSource[0] + tuplePosDest[0]) / 2)
                    bille1ARetirerColonne = int((tuplePosSource[1] + tuplePosDest[1]) / 2)
                    positionBille1ARetirer = {CONST.NLINE: bille1ARetirerLigne, CONST.NCOL: bille1ARetirerColonne}
                    bille2ARetirerLigne = int((tuplePosSource[0] + tuplePosDest[0]) / 2)
                    bille2ARetirerColonne = int((tuplePosSource[1] + tuplePosDest[1]) / 2) + 1
                    positionBille2ARetirer = {CONST.NLINE: bille2ARetirerLigne, CONST.NCOL: bille2ARetirerColonne}
                else:
                    bille1ARetirerLigne = int((tuplePosSource[0] + tuplePosDest[0]) / 2)
                    bille1ARetirerColonne = int((tuplePosSource[1] + tuplePosDest[1]) / 2)
                    positionBille1ARetirer = {CONST.NLINE: bille1ARetirerLigne, CONST.NCOL: bille1ARetirerColonne}
                    bille2ARetirerLigne = int((tuplePosSource[0] + tuplePosDest[0]) / 2) + 1
                    bille2ARetirerColonne = int((tuplePosSource[1] + tuplePosDest[1]) / 2)
                    positionBille2ARetirer = {CONST.NLINE: bille2ARetirerLigne, CONST.NCOL: bille2ARetirerColonne}
                if getPropertyPlateau(plateau,positionBille1ARetirer) != CONST.EMPTY:
                    listeASupprimer.append(construireCouple(positionBille1ARetirer, getBillePlateau(plateau, positionBille1ARetirer)))
                    if getPropertyPlateau(plateau,positionBille2ARetirer) != CONST.EMPTY:
                        listeASupprimer.append(construireCouple(positionBille2ARetirer, getBillePlateau(plateau, positionBille2ARetirer)))
                        deplacement = construireDeplacement(construireCouple(positionSource, getBillePlateau(plateau, positionSource)),positionDestination, listeASupprimer)
                    else:
                        deplacement = construireDeplacement(construireCouple(positionSource, getBillePlateau(plateau, positionSource)),positionDestination, listeASupprimer)
                elif getPropertyPlateau(plateau,positionBille2ARetirer) != CONST.EMPTY:
                    listeASupprimer.append(construireCouple(positionBille2ARetirer, getBillePlateau(plateau, positionBille2ARetirer)))
                    deplacement = construireDeplacement(construireCouple(positionSource, getBillePlateau(plateau, positionSource)),positionDestination, listeASupprimer)
            #retirer 3 billes
            elif plateau[tuplePosSource[0]][tuplePosSource[1]][CONST.PROPERTY] == CONST.THREE:
                if tuplePosSource[0] == tuplePosDest[0]:
                    bille1ARetirerLigne = int((tuplePosSource[0] + tuplePosDest[0]) / 2)
                    bille1ARetirerColonne = int((tuplePosSource[1] + tuplePosDest[1]) / 2) - 1
                    positionBille1ARetirer = {CONST.NLINE: bille1ARetirerLigne, CONST.NCOL: bille1ARetirerColonne}
                    bille2ARetirerLigne = int((tuplePosSource[0] + tuplePosDest[0]) / 2)
                    bille2ARetirerColonne = int((tuplePosSource[1] + tuplePosDest[1]) / 2)
                    positionBille2ARetirer = {CONST.NLINE: bille2ARetirerLigne, CONST.NCOL: bille2ARetirerColonne}
                    bille3ARetirerLigne = int((tuplePosSource[0] + tuplePosDest[0]) / 2)
                    bille3ARetirerColonne = int((tuplePosSource[1] + tuplePosDest[1]) / 2) + 1
                    positionBille3ARetirer = {CONST.NLINE: bille3ARetirerLigne, CONST.NCOL: bille3ARetirerColonne}
                else:
                    bille1ARetirerLigne = int((tuplePosSource[0] + tuplePosDest[0]) / 2) - 1
                    bille1ARetirerColonne = int((tuplePosSource[1] + tuplePosDest[1]) / 2)
                    positionBille1ARetirer = {CONST.NLINE: bille1ARetirerLigne, CONST.NCOL: bille1ARetirerColonne}
                    bille2ARetirerLigne = int((tuplePosSource[0] + tuplePosDest[0]) / 2)
                    bille2ARetirerColonne = int((tuplePosSource[1] + tuplePosDest[1]) / 2)
                    positionBille2ARetirer = {CONST.NLINE: bille2ARetirerLigne, CONST.NCOL: bille2ARetirerColonne}
                    bille3ARetirerLigne = int((tuplePosSource[0] + tuplePosDest[0]) / 2) + 1
                    bille3ARetirerColonne = int((tuplePosSource[1] + tuplePosDest[1]) / 2)
                    positionBille3ARetirer = {CONST.NLINE: bille3ARetirerLigne, CONST.NCOL: bille3ARetirerColonne}

                if getPropertyPlateau(plateau,positionBille1ARetirer) != CONST.EMPTY:
                    listeASupprimer.append(construireCouple(positionBille1ARetirer, getBillePlateau(plateau, positionBille1ARetirer)))
                    if getPropertyPlateau(plateau,positionBille2ARetirer) != CONST.EMPTY:
                        listeASupprimer.append(construireCouple(positionBille2ARetirer, getBillePlateau(plateau, positionBille2ARetirer)))
                        if getPropertyPlateau(plateau,positionBille3ARetirer) != CONST.EMPTY:
                            listeASupprimer.append(construireCouple(positionBille3ARetirer,getBillePlateau(plateau, positionBille3ARetirer)))
                            deplacement = construireDeplacement(construireCouple(positionSource, getBillePlateau(plateau, positionSource)),positionDestination, listeASupprimer)
                        else:
                            deplacement = construireDeplacement(construireCouple(positionSource, getBillePlateau(plateau, positionSource)),positionDestination, listeASupprimer)
                    elif getPropertyPlateau(plateau,positionBille3ARetirer) != CONST.EMPTY:
                        listeASupprimer.append(construireCouple(positionBille3ARetirer,getBillePlateau(plateau, positionBille3ARetirer)))
                        deplacement = construireDeplacement(construireCouple(positionSource, getBillePlateau(plateau, positionSource)),positionDestination, listeASupprimer)
                    else:
                        deplacement = construireDeplacement(construireCouple(positionSource, getBillePlateau(plateau, positionSource)),positionDestination, listeASupprimer)
                elif getPropertyPlateau(plateau,positionBille2ARetirer) != CONST.EMPTY:
                        listeASupprimer.append(construireCouple(positionBille2ARetirer, getBillePlateau(plateau, positionBille2ARetirer)))
                        if getPropertyPlateau(plateau,positionBille3ARetirer) != CONST.EMPTY:
                            listeASupprimer.append(construireCouple(positionBille3ARetirer,getBillePlateau(plateau, positionBille3ARetirer)))
                            deplacement = construireDeplacement(construireCouple(positionSource, getBillePlateau(plateau, positionSource)),positionDestination, listeASupprimer)
                        else:
                            deplacement = construireDeplacement(construireCouple(positionSource, getBillePlateau(plateau, positionSource)),positionDestination, listeASupprimer)
                elif getPropertyPlateau(plateau,positionBille3ARetirer) != CONST.EMPTY:
                    listeASupprimer.append(construireCouple(positionBille3ARetirer,getBillePlateau(plateau, positionBille3ARetirer)))
                    deplacement = construireDeplacement(construireCouple(positionSource, getBillePlateau(plateau, positionSource)),positionDestination, listeASupprimer)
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

def annulerDeplacementPlateau(plateau: list, deplacement: dict)->None:
    """
    Annule les déplacements précédents

    :param plateau: un plateau de jeu
    :param deplacement: le déplacement d'une bille sous format dict
    :return: None
    """
    for i in range(len(deplacement[CONST.RM_LST])):
        setBillePlateau(plateau,tupleToPosition(deplacement[CONST.RM_LST][i][0]),getBillePlateau(plateau, tupleToPosition(deplacement[CONST.DST])))
    viderPositionPlateau(plateau, tupleToPosition(deplacement[CONST.DST]))
    setBillePlateau(plateau, tupleToPosition(deplacement[CONST.SRC][0]),
                    getBillePlateau(plateau, tupleToPosition(deplacement[CONST.RM_LST][i][0])))
    return None

def chercherDeplacementsPlateau(plateau:list)->list[dict] | list[None]:
    nbLignePlateau = getDimensionsPlateau(plateau)[0]
    nbColonnePlateau = getDimensionsPlateau(plateau)[1]
    listeDeplacements = []
    for i in range(nbLignePlateau):
        for j in range(nbColonnePlateau):
            position = plateau[i][j]
            if position is not None and isBillePlateau(plateau,tupleToPosition((i,j))):
                #Si la bille est une bille simple
                if position[CONST.PROPERTY] == CONST.PEG:
                    if verifierPositionPlateau(plateau,tupleToPosition((i-2,j))):
                        if isPositionVidePlateau(plateau,tupleToPosition((i-2,j))) and isBillePlateau(plateau,tupleToPosition((i-1,j))):
                            listeDeplacements.append(getDeplacementPlateau(plateau,tupleToPosition((i,j)),tupleToPosition((i-2,j))))
                    if verifierPositionPlateau(plateau,tupleToPosition((i+2,j))):
                        if isPositionVidePlateau(plateau,tupleToPosition((i+2,j))) and isBillePlateau(plateau,tupleToPosition((i+1,j))):
                            listeDeplacements.append(getDeplacementPlateau(plateau,tupleToPosition((i,j)),tupleToPosition((i+2,j))))
                    if verifierPositionPlateau(plateau,tupleToPosition((i,j-2))):
                        if isPositionVidePlateau(plateau,tupleToPosition((i,j-2))) and isBillePlateau(plateau,tupleToPosition((i,j-1))):
                            listeDeplacements.append(getDeplacementPlateau(plateau,tupleToPosition((i,j)),tupleToPosition((i,j-2))))
                    if verifierPositionPlateau(plateau,tupleToPosition((i,j+2))):
                        if isPositionVidePlateau(plateau,tupleToPosition((i,j+2))) and isBillePlateau(plateau,tupleToPosition((i,j+1))):
                            listeDeplacements.append(getDeplacementPlateau(plateau,tupleToPosition((i,j)),tupleToPosition((i,j+2))))
                #Si la bille est une bille 2
                elif position[CONST.PROPERTY] == CONST.TWO:
                    if verifierPositionPlateau(plateau, tupleToPosition((i-3,j))):
                        if isPositionVidePlateau(plateau,tupleToPosition((i-3,j))) and (isBillePlateau(plateau,tupleToPosition((i-2,j))) or isBillePlateau(plateau,tupleToPosition((i-1,j)))):
                            listeDeplacements.append(getDeplacementPlateau(plateau,tupleToPosition((i,j)),tupleToPosition((i-3,j))))
                    if verifierPositionPlateau(plateau,tupleToPosition((i+3,j))):
                        if isPositionVidePlateau(plateau,tupleToPosition((i+3,j))) and (isBillePlateau(plateau,tupleToPosition((i+2,j))) or isBillePlateau(plateau,tupleToPosition((i+1,j)))):
                            listeDeplacements.append(getDeplacementPlateau(plateau,tupleToPosition((i,j)),tupleToPosition((i+3,j))))
                    if verifierPositionPlateau(plateau,tupleToPosition((i,j-3))):
                        if isPositionVidePlateau(plateau,tupleToPosition((i,j-3))) and (isBillePlateau(plateau,tupleToPosition((i,j-2))) or isBillePlateau(plateau,tupleToPosition((i,j-1)))):
                            listeDeplacements.append(getDeplacementPlateau(plateau,tupleToPosition((i,j)),tupleToPosition((i,j-3))))
                    if verifierPositionPlateau(plateau,tupleToPosition((i,j+3))):
                        if isPositionVidePlateau(plateau,tupleToPosition((i,j+3))) and (isBillePlateau(plateau,tupleToPosition((i,j+2))) or isBillePlateau(plateau,tupleToPosition((i,j+1)))):
                            listeDeplacements.append(getDeplacementPlateau(plateau,tupleToPosition((i,j)),tupleToPosition((i,j+3))))
                #Si la bille est une bille 3
                elif position[CONST.PROPERTY] == CONST.THREE:
                    if verifierPositionPlateau(plateau, tupleToPosition((i-4,j))):
                        if isPositionVidePlateau(plateau,tupleToPosition((i-4,j))) and (isBillePlateau(plateau,tupleToPosition((i-3,j))) or isBillePlateau(plateau,tupleToPosition((i-2,j))) or isBillePlateau(plateau,tupleToPosition((i-1,j)))):
                            listeDeplacements.append(getDeplacementPlateau(plateau,tupleToPosition((i,j)),tupleToPosition((i-4,j))))
                    if verifierPositionPlateau(plateau, tupleToPosition((i+4,j))):
                        if isPositionVidePlateau(plateau,tupleToPosition((i+4,j))) and (isBillePlateau(plateau,tupleToPosition((i+3,j))) or isBillePlateau(plateau,tupleToPosition((i+2,j))) or isBillePlateau(plateau,tupleToPosition((i+1,j)))):
                            listeDeplacements.append(getDeplacementPlateau(plateau,tupleToPosition((i,j)),tupleToPosition((i+4,j))))
                    if verifierPositionPlateau(plateau, tupleToPosition((i,j-4))):
                        if isPositionVidePlateau(plateau,tupleToPosition((i,j-4))) and (isBillePlateau(plateau,tupleToPosition((i,j-3))) or isBillePlateau(plateau,tupleToPosition((i,j-2))) or isBillePlateau(plateau,tupleToPosition((i,j-1)))):
                            listeDeplacements.append(getDeplacementPlateau(plateau,tupleToPosition((i,j)),tupleToPosition((i,j-4))))
                    if verifierPositionPlateau(plateau, tupleToPosition((i,j+4))):
                        if isPositionVidePlateau(plateau,tupleToPosition((i,j+4))) and (isBillePlateau(plateau,tupleToPosition((i,j+3))) or isBillePlateau(plateau,tupleToPosition((i,j+2))) or isBillePlateau(plateau,tupleToPosition((i,j+1)))):
                            listeDeplacements.append(getDeplacementPlateau(plateau,tupleToPosition((i,j)),tupleToPosition((i,j+4))))
    return listeDeplacements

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