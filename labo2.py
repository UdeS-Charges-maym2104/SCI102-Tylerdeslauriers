

from datetime import datetime

def salutations(nom):
    return f"Bonjour {nom}."

def age(annee_naissance):
    annee_naissance = int(annee_naissance)
    annee_courante = datetime.now().year
    return f"Votre âge est {annee_courante - annee_naissance} ans."
