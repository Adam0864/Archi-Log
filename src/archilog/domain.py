from archilog.data import *
import uuid


from dataclasses import dataclass


def calculeDesParts(nomc: str):
    montantTotal=afficherCagnotte(nomc)[1]
    nbPersonnes=len(afficherDepenses(nomc))
    if nbPersonnes == 0:
        return None
    TTCparpersonne = montantTotal / nbPersonnes
    gagnant,perdant = répartitionDesPersonnes(nomc,TTCparpersonne)
    dicQuidoitaqui = {}

    for personneEndettée in perdant.keys():
        for riche in gagnant.keys():
            if perdant[personneEndettée]<0 and gagnant[riche]!=0:
                calcul = perdant[personneEndettée]+gagnant[riche]
                if calcul>0:
                    print(personneEndettée+" doit "+str(abs(perdant[personneEndettée]))+" à "+riche)
                    dicQuidoitaqui[personneEndettée] = (abs(perdant[personneEndettée]), riche)
                    gagnant[riche] = calcul
                    perdant[personneEndettée] = 0
                else:
                    print(personneEndettée+" doit "+str(gagnant[riche])+" à "+riche)
                    dicQuidoitaqui[personneEndettée] = (gagnant[riche], riche)
                    gagnant[riche] = 0
                    perdant[personneEndettée] = calcul
    return dicQuidoitaqui

def répartitionDesPersonnes(nomc,TTCparpersonne):
    gagnant = {}
    perdant = {}
    personneList = afficherDepenses(nomc)
    if len(personneList)==0:
        return gagnant,perdant
    for personne in personneList:
        credit = float(personne[2]) - TTCparpersonne
        if credit > 0:
            gagnant[personne[1]] = credit
        elif credit < 0:
            perdant[personne[1]] = credit
    return gagnant,perdant
