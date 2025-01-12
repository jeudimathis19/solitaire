# Model/Jeu.py

from Model.Consts import CONST
from Model.Plateau import *
from Model.Position import *

#
# Stockage du jeu consistant en :
# - Un plateau stocké dans la clé const.BOARD
# - Une position désignant la bille à retirer dans la clé const.CENTER
# - Les éventuels axes de symétrie dans la clé const.SYMMETRIES
#


def type_jeu(jeu: dict) -> bool:
    """
    Détermine si le paramètre peut être un jeu ou non

    :param jeu: paramètre à tester
    :return: True si le paramètre est un jeu, False sinon
    """
    if type(jeu) is not dict:
        return False
    if len(jeu) < 4  or CONST.BOARD not in jeu or CONST.CENTER not in jeu or CONST.SYMMETRIES not in jeu\
            or CONST.NAME not in jeu:
        return False
    if jeu[CONST.NAME] not in CONST.CONFIGURATIONS:
        return False
    if not type_plateau(jeu[CONST.BOARD]):
        return False
    if not type_position(jeu[CONST.CENTER]):
        return False
    if jeu[CONST.SYMMETRIES] not in CONST.SYMMETRY_VALUES:
        return False
    return True

def construireJeu(nom:str)-> dict:
    """
    Construit un jeu en fonction du nom en paramètre

    :param jeu: nom du type de plateau
    :return: dictionnaire du jeu
    :raise TypeError: le paramètre n’est pas une chaîne de caractères
    :raise ValueError: La configuration n’est pas reconnue.
    """
    if type(nom) is not str:
        raise TypeError("construireJeu : le paramètre n’est pas une chaîne de caractères ")
    if nom not in CONST.CONFIGURATIONS:
        raise ValueError("construireJeu : La configuration n’est pas reconnue. ")
    jeu = {}
    if nom == CONST.ENGLISH:
        jeu = {CONST.NAME: CONST.ENGLISH, CONST.BOARD: construirePlateauAnglais(),
               CONST.CENTER:{CONST.NLINE:3,CONST.NCOL:3},CONST.SYMMETRIES:CONST.ALL}
    if nom == CONST.GERMAN:
        jeu = {CONST.NAME: CONST.GERMAN, CONST.BOARD: construirePlateauAllemand(),
               CONST.CENTER:{CONST.NLINE:4,CONST.NCOL:4},CONST.SYMMETRIES:CONST.ALL}
    if nom == CONST.EUROPE:
        jeu = {CONST.NAME: CONST.EUROPE, CONST.BOARD: construirePlateauEurope(),
               CONST.CENTER: {CONST.NLINE: 2, CONST.NCOL: 3}, CONST.SYMMETRIES: CONST.ALL}
    if nom == CONST.ASYMMETRIC:
        jeu = {CONST.NAME: CONST.ASYMMETRIC, CONST.BOARD: construirePlateauAsymetrique(),
               CONST.CENTER: {CONST.NLINE: 4, CONST.NCOL: 3}, CONST.SYMMETRIES: CONST.NONE}
    if nom == CONST.DIAMOND:
        jeu = {CONST.NAME: CONST.DIAMOND, CONST.BOARD: construirePlateauDiamant(),
               CONST.CENTER: {CONST.NLINE: 4, CONST.NCOL: 4}, CONST.SYMMETRIES: CONST.ALL}
    return jeu

def getNomJeu(jeu:dict)-> str:
    """
    Retrouve le nom d'un jeu mis en paramètre
    :param jeu: Un jeu
    :return: Le nom du jeu
    """
    if not type_jeu(jeu):
        raise TypeError("getNomJeu : Le paramètre ne représente pas un jeu")
    return jeu[CONST.NAME]

def getCentreJeu(jeu:dict)->dict:
    """
    Retrouve le centre d'un jeu mis en paramètre
    :param jeu: Un jeu
    :return: Le centre du jeu
    """
    if not type_jeu(jeu):
        raise TypeError("getCentreJeu : Le paramètre ne représente pas un jeu")
    return jeu[CONST.CENTER]

def getPlateauJeu(jeu:dict)->list:
    """
    Retourne le plateau d'un jeu mis en paramètre
    :param jeu: Un jeu
    :return: Le centre du jeu
    """
    if not type_jeu(jeu):
        raise TypeError("getPlateauJeu : Le paramètre ne représente pas un jeu")
    return jeu[CONST.BOARD]

def getSymetriesJeu(jeu:dict)->str|None:
    """
    Retourne le plateau d'un jeu mis en paramètre
    :param jeu: Un jeu
    :return: Si le jeu est symétrique ou non
    """
    if not type_jeu(jeu):
        raise TypeError("getSymetriesJeu : Le paramètre ne représente pas un jeu")
    return jeu[CONST.SYMMETRIES]

def getScoreJeu(jeu:dict)-> int:
    if not type_jeu(jeu):
        raise TypeError("getScoreJeu : le paramètre n’est pas un jeu")
    return getScorePlateau(getPlateauJeu(jeu),getCentreJeu(jeu))