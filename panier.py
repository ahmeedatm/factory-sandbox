def articles():
    return [("Lait", 1), ("Riz", 2), ("Pain", 3)]


def total(articles):
    """Rend la somme des prix d'une liste de couples (nom, prix)."""
    return sum(prix for _, prix in articles)
