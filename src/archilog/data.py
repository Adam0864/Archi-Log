from dataclasses import dataclass
import uuid
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, insert, select,Date,delete,update,func


DATABASE = "appli_cagnotte.db"
engine = create_engine("sqlite:///"+DATABASE)
metadata = MetaData()

cagnottes = Table(
    "cagnottes",
    metadata,
    Column("nom", String, primary_key=True),
    Column("montant", Integer, default=0)
)

depenses = Table(
    "depenses",
    metadata,
    Column("nomC", String, primary_key=True),
    Column("nomP", String, primary_key=True),
    Column("montant", Integer),
    Column("date", Date)
)

metadata.create_all(engine)

"""
with get_db() as db:
    db.execute(
            CREATE TABLE IF NOT EXISTS cagnottes(
                nom TEXT PRIMARY KEY,
                montant INTEGER DEFAULT 0
            )
        )
    db.execute(
            CREATE TABLE IF NOT EXISTS depenses(
                nomC TEXT,
                nomP TEXT,
                montant INTEGER,
                date TEXT
            )
        )
"""

@dataclass
class Item:
    id: uuid.UUID
    name: str


def creerCagnotte(name: str):
    with engine.connect() as db:
        db.execute(insert(cagnottes).values(nom=name))
        db.commit()


def supprimerCagnotte(name: str):
    with engine.connect() as db:
        db.execute(delete(depenses).where(depenses.c.nomC==name))
        db.execute(delete(cagnottes).where(cagnottes.c.nom==name))
        db.commit()


def afficherCagnotte(nomc: str = ""):
    with engine.connect() as db:
        if nomc == "":
            return db.execute(select(cagnottes)).fetchall()
        return db.execute(select(cagnottes).where(cagnottes.c.nom==nomc)).fetchone()


def afficherDepenses(nomc: str = "", nomp: str = ""):
    with engine.connect() as db:
        return db.execute(
                select(depenses).where(
    (depenses.c.nomC.like("%" + nomc + "%")) &
    (depenses.c.nomP.like("%" + nomp + "%")))).fetchall()


def creerDepense(nomc: str, nomp: str, montant: int):
    if montant <= 0:
        return
    with engine.connect() as db:
        existing = db.execute(
            select(depenses.c.montant)
            .where(depenses.c.nomC.like("%" + nomc + "%"))
            .where(depenses.c.nomP.like("%" + nomp + "%"))
        ).fetchone()

        if existing:
            stmt = (
                update(depenses)
                .where(depenses.c.nomC == nomc)
                .where(depenses.c.nomP == nomp)
                .values(
                    montant=depenses.c.montant + montant,
                    date=func.current_date()
                )
            )
            db.execute(stmt)
        else:
            stmt = insert(depenses).values(
                nomC=nomc,
                nomP=nomp,
                montant=montant,
                date=func.current_date()
            )
            db.execute(stmt)

        stmt_cagnotte = (
            update(cagnottes)
            .where(cagnottes.c.nom == nomc)
            .values(
                montant=cagnottes.c.montant + montant
            )
        )
        db.execute(stmt_cagnotte)
        db.commit()


def supprimerTout():
    with engine.connect() as db:
        db.execute(delete(depenses))
        db.execute(delete(cagnottes))
        db.commit()


def supprimerDepense(nomc: str, nomp: str):
    with engine.connect() as db:
        montant = db.execute(
            select(depenses.c.montant)
            .where(depenses.c.nomC == nomc)
            .where(depenses.c.nomP == nomp)
        ).fetchone()

        if not montant:
            return

        db.execute(
            delete(depenses)
            .where(depenses.c.nomC == nomc)
            .where(depenses.c.nomP == nomp)
        )

        db.execute(
            update(cagnottes)
            .where(cagnottes.c.nom == nomc)
            .values(
                montant=cagnottes.c.montant - montant[0]
            )
        )
        db.commit()