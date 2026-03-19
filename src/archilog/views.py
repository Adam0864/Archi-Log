from flask import Flask, render_template, request,Blueprint, render_template
from archilog.data import afficherCagnotte, creerCagnotte, supprimerCagnotte, depenses, afficherDepenses,creerDepense,supprimerDepense
from archilog.domain import calculeDesParts

from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import DataRequired


class MyForm(FlaskForm):
    name = StringField('name', validators=[DataRequired()])



web_ui = Blueprint("web_ui", __name__)
@web_ui.route("/")
def show():
    return render_template("index.html")

def create_app():
    app = Flask(__name__)
    from archilog.views import web_ui
    app.config['SECRET_KEY'] = "ma_cle"
    app.register_blueprint(web_ui, url_prefix="/")
    return app

@web_ui.route("/index")
def index():
    cagnottes = afficherCagnotte("")
    depenses = afficherDepenses("")
    return render_template("index.html", db=cagnottes, dbDepenses=depenses)


@web_ui.route("/creercagnotte", methods=["GET", "POST"])
def creercagnottes():
    form = MyForm()
    if form.validate_on_submit():
        name = form.name.data
        creerCagnotte(name)
        return render_template(
            "index.html",
            db=afficherCagnotte(""),
            dbDepenses=afficherDepenses("")
        )
    return render_template("creercagnotte.html", form=form)

@web_ui.route("/supprimerCagnotte", methods=["POST"])
def supprimercagnottes():
    name = request.form["name"]
    supprimerCagnotte(name)
    return render_template("index.html", db=afficherCagnotte(""), dbDepenses=afficherDepenses(""))

@web_ui.route("/creerdepense",methods=["GET", "POST"])
def creerdepense():
    if request.method == "POST":
        nameC = request.form["nameC"]
        nameP = request.form["nameP"]
        montant = int(request.form["montant"])

        if montant <= 0:
            return render_template("creerdepense.html", cagnottes=afficherCagnotte(""), code_erreur=1)

        creerDepense(nameC, nameP, montant)

        return render_template("index.html",
                               db=afficherCagnotte(""),
                               dbDepenses=afficherDepenses(""))

    cagnottes = afficherCagnotte("")
    return render_template("creerdepense.html", cagnottes=cagnottes, code_erreur=0)

@web_ui.route("/supprimerDepense", methods=["POST"])
def supprimerdepense():
    nameC = request.form["nameC"]
    nameP = request.form["nameP"]
    supprimerDepense(nameC,nameP)
    return render_template("index.html", db=afficherCagnotte(""), dbDepenses=afficherDepenses(""))

@web_ui.route("/quidoitaqui")
def quidoitaqui():
    cagnottes = afficherCagnotte("")
    listeDesCalculeDesParts = []
    for i in range(len(cagnottes)):
        cagnotte = cagnottes[i][0]
        if len(afficherDepenses(cagnotte)) == 0:
            continue
        listeDesCalculeDesParts.append((cagnotte,calculeDesParts(cagnotte)))
    return render_template("quidoitaqui.html", db=listeDesCalculeDesParts)


