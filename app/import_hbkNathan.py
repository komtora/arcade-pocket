
import xml.etree.ElementTree as ET
from decimal import Decimal
from pathlib import Path

from flask import Flask, abort, current_app

app = Flask(__name__)

# Emplacement des données dans le conteneur Docker
DATA_DIR = Path("/data")

FICHIER_XHB = DATA_DIR / "Compte_Nathan.xhb"
FICHIER_HTML = DATA_DIR / "montant_tot.html"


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

        # Lecture du fichier HTML
        with open(FICHIER_HTML, "r", encoding="utf-8") as f:
            html_content = f.read()

        # Remplacement du marqueur par le montant calculé
        html_modifie = html_content.replace("[[SOLDE]]", solde_str)

        return html_modifie

    except Exception:
        # Journalisation de l'erreur côté serveur
        current_app.logger.exception(
            "Erreur lors du calcul ou de la lecture du solde"
        )

        # Ne jamais afficher un faux montant
        abort(500, description="Impossible de consulter le solde.")


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=False, port=5022)
