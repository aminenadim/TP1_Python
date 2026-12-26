import functools
import inspect


def valider_positif(*noms: str):
    """Valide que les paramètres nommés sont strictement positifs."""
    def decorator(func):
        signature = inspect.signature(func)

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            arguments = signature.bind(*args, **kwargs).arguments
            for nom in noms:
                if nom in arguments:
                    valeur = arguments[nom]
                    if not isinstance(valeur, (int, float)) or valeur <= 0:
                        raise ValueError(f"'{nom}' doit être un nombre positif.")
            return func(*args, **kwargs)
        return wrapper
    return decorator


class Rectangle:
    @valider_positif("largeur", "hauteur")
    def __init__(self, largeur: float, hauteur: float):
        self.largeur = largeur
        self.hauteur = hauteur

    @valider_positif("facteur")
    def aire(self, facteur: float = 1.0) -> float:
        return self.largeur * self.hauteur * facteur


if __name__ == "__main__":
    rect = Rectangle(5, 10)
    print(rect.aire())
    print(rect.aire(facteur=2))

    for essai in (lambda: Rectangle(-5, 10), lambda: rect.aire(facteur=-1)):
        try:
            essai()
        except ValueError as e:
            print(f"Erreur : {e}")