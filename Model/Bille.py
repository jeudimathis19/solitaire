# Model/Bille.py
#

from Model.Consts import CONST
from Model.debug import debug

#
# La bille
#
# L'objet bille va représenter à la fois la bille du jeu et le "trou" sans bille !
#
# La bille sera représentée par un dictionnaire.
# Une bille pourra être :
#   - vide (absence de bille) : CONST.EMPTY
#   - normale : CONST.PEG
#   - bille pouvant passer par-dessus au plus deux billes : CONST.TWO
#   - bille pouvant passer par-dessus au plus trois billes : CONST.THREE
#   - bille entraînant ses voisines de gauche et droite dans la suppression : CONST.HORIZONTAL
#   - bille entraînant ses voisines de bas et haut dans la suppression : CONST.VERTICAL
#   - bille entraînant toutes ses voisines (gauche, droite, bas et haut) dans la suppression : CONST.BOTH
# Cet état est sauvegardé dans la clé :
#   - CONST.PROPERTY
#
# Toutes les propriétés possibles sont énumérées dans l'ensemble' CONST.PROPERTIES
#


def type_bille(bille: dict) -> bool:
    """
    Permet de vérifier si l'argument peut correspondre ou non à une bille

    :param bille: Objet dont on veut tester le type
    :return: True s'il s'agit d'une bille, False sinon.
    """
    if type(bille) is not dict:
        debug(f"La bille {bille} n'est pas un dictionnaire")
        return False
    if CONST.PROPERTY not in bille:
        debug("La clé const.PROPERTY n'est pas dans le dictionnaire")
        return False
    if bille[CONST.PROPERTY] not in CONST.PROPERTIES:
        debug(f"La valeur {bille[CONST.PROPERTY]} ne fait pas partie des propriétés {CONST.PROPERTIES}")
        return False
    return True

def construireBille(prop: str = CONST.PEG)-> dict[str, str]:
    """
    Fonction permettant de construire une bille avec la propriété donnée

    :param prop: Propriété de la bille à construire (par défaut, simple bille)
    :return: Dictionnaire représentant une bille
    :raise TypeError: Si le paramètre n’est pas une chaîne de caractères
    :raise ValueError: Si le paramètre ne correspond pas à une propriété
    """
    if type(prop) is not str:
        raise TypeError("construireBille : Le paramètre n’est pas une chaîne de caractères")
    if prop not in CONST.PROPERTIES:
        raise ValueError(f"construireBille : la propriété {prop} n’est pas reconnue")
    return {CONST.PROPERTY:prop}

def construireVide()-> dict[str, str]:
    """
    Fonction permettant de construire une case vide

    :return: Dictionnaire représentant une case vide
    """
    return {CONST.PROPERTY:CONST.EMPTY}

def getPropertyBille(bille: dict[str,str])->str:
    """
    Fonction permettant d'obtenir la propriété d'une bille

    :param bille: Dictionnaire représentant une bille dont on veut tester le type
    :return: La propriété de la bille passée en paramètre
    :raise TypeError: si le paramètre n'est pas un dictionnaire
    """
    if not type_bille(bille):
        raise TypeError("getPropertyBille : Le paramètre n’est pas une bille")
    return bille[CONST.PROPERTY]

def setPropertyBille(bille: dict, prop: str)-> None:
    """
    Fonction permettant de changer la propriété d'une bille

    :param bille: Bille dont il faut modifier sa propriété
    :param prop: Les propriétés qu'il faut applique à la bille
    :return: None
    :raise TypeError: si le premier paramètre n'est pas un dictionnaire
    :raise TypeError: si le second paramètre n'est pas une chaine de caractères
    :raise ValueError: si le second paramètre n'est pas une propriété
    """
    if not type_bille(bille):
        raise TypeError("setPropertyBille : Le premier paramètre n’est pas une bille")
    if type(prop) is not str:
        raise TypeError("setPropertyBille : Le second paramètre n’est pas une chaîne de caractères.")
    if prop not in CONST.PROPERTIES:
        raise ValueError(f"setPropertyBille : Le second paramètre {prop} n’est pas une propriété")
    bille[CONST.PROPERTY] = prop
    return None