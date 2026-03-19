from flask import Flask, render_template, request,Blueprint, render_template
from archilog.data import afficherCagnotte, creerCagnotte, supprimerCagnotte, depenses, afficherDepenses,creerDepense,supprimerDepense
from archilog.domain import calculeDesParts

app = Flask(__name__)


web_ui = Blueprint("web_ui", __name__)
@web_ui.route("/")
def show():
    return render_template("index.html")
@app.route("/index")
def index():
    cagnottes = afficherCagnotte("")
    depenses = afficherDepenses("")
    return render_template("index.html",db=cagnottes,dbDepenses=depenses)


@app.route("/creercagnotte", methods=["GET", "POST"])
def creercagnottes():
    if request.method == "POST":
        name = request.form["name"]
        creerCagnotte(name)
        return render_template("index.html", db=afficherCagnotte(""), dbDepenses=afficherDepenses(""))
    return render_template("creercagnotte.html")

@app.route("/supprimerCagnotte", methods=["POST"])
def supprimercagnottes():
    name = request.form["name"]
    supprimerCagnotte(name)
    return render_template("index.html", db=afficherCagnotte(""),dbDepenses=afficherDepenses(""))

@app.route("/creerdepense",methods=["GET", "POST"])
def creerdepense():
    if request.method == "POST":
        nameC = request.form["nameC"]
        nameP = request.form["nameP"]
        montant = int(request.form["montant"])

        if montant <= 0:
            return render_template("creerdepense.html",cagnottes=afficherCagnotte(""),code_erreur=1)

        creerDepense(nameC, nameP, montant)

        return render_template("index.html",
                               db=afficherCagnotte(""),
                               dbDepenses=afficherDepenses(""))

    cagnottes = afficherCagnotte("")
    return render_template("creerdepense.html",cagnottes=cagnottes,code_erreur=0)

@app.route("/supprimerDepense", methods=["POST"])
def supprimerdepense():
    nameC = request.form["nameC"]
    nameP = request.form["nameP"]
    supprimerDepense(nameC,nameP)
    return render_template("index.html", db=afficherCagnotte(""),dbDepenses=afficherDepenses(""))

@app.route("/quidoitaqui")
def quidoitaqui():
    cagnottes = afficherCagnotte("")
    listeDesCalculeDesParts = []
    for i in range(len(cagnottes)):
        cagnotte = cagnottes[i][0]
        if len(afficherDepenses(cagnotte)) == 0:
            continue
        listeDesCalculeDesParts.append((cagnotte,calculeDesParts(cagnotte)))
    return render_template("quidoitaqui.html",db=listeDesCalculeDesParts)


import click
import uuid

from dataclasses import dataclass

@dataclass
class Item:
    id: uuid.UUID
    name: str


@click.group()
def cli():
    pass


@cli.command()
@click.option("-n", "--name", prompt="Name", help="The name of the item.")
def créerCagnotte(name: str):
    creerCagnotte(name)

@cli.command()
@click.option("-n", "--name", prompt="Name", help="The name of the item.")
def supprimerCagnotte(name: str):
    supprimercagnottes(name)

@cli.command()
def Afficher():
    afficherCagnotte()

@cli.command()
@click.option( "--nomc", prompt="nomc", help="The name of the cagnotte.")
@click.option( "--nomp", prompt="nomp", help="The name of the participant.")
@click.option( "--montant", prompt="Montant", help="The montant of the depense.")
def créerDepense(nomc: str,nomp : str,montant:int):
    creerDepense(nomc,nomp,montant)

@cli.command()
def supprimerTout():
    supprimerTout()

@cli.command()
@click.option( "--nomc", prompt="nomc", help="The name of the cagnotte.")
@click.option( "--nomp", prompt="nomp", help="The name of the participant.")
def supprimerDepense(nomc: str,nomp: str):
    supprimerdepense(nomc,nomp)

@cli.command()
@click.option( "--nomc", prompt="nomc", help="The name of the cagnotte.")
def calculeDesParts(nomc: str):
    calculeDesParts(nomc)

def répartitionDesPersonnes(nomc,TTCparpersonne):
    quidoitaqui(nomc,TTCparpersonne)