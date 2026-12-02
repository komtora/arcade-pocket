
import xml.etree.ElementTree as ET
from decimal import Decimal
from pathlib import Path

from flask import Flask, abort, current_app, render_template

app = Flask(__name__)

# Emplacement des données dans le conteneur
DATA_DIR = Path("/data")

FICHIER_XHB = DATA_DIR / "Compte_Nathan.xhb"


def calculer_solde():
    # Lecture du fichier HomeBank
    tree = ET.parse(FICHIER_XHB)
    root = tree.getroot()

    account = root.find("account")

    if account is None:
        raise ValueError("Compte HomeBank introuvable")

    solde = Decimal(account.get("initial", "0"))

    for ope in root.findall("ope"):
        solde += Decimal(ope.get("amount", "0"))

    return f"{solde:.2f}"


@app.route("/")
def index():

    try:
        solde_str = calculer_solde()

        # Flask injecte le solde dans le modèle HTML
        return render_template("montant_tot.html", solde=solde_str)

    except Exception:
        # Journalisation de l'erreur côté serveur
        current_app.logger.exception(
            "Erreur lors du calcul du solde"
        )

        # Ne jamais afficher un faux montant
        abort(500, description="Impossible de consulter le solde.")


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=False, port=5022)