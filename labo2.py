def age(annee_naissance: int) -> str:
    """
    Retourne "Votre âge est _age_ ans."
    où _age_ est calculé à partir de l'année de naissance reçue.
    """
    from datetime import date
    annee_courante = date.today().year
    age_calc = annee_courante - int(annee_naissance)
    if age_calc < 0:
        age_calc = 0
    return f"Votre âge est {age_calc} ans."
