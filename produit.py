from dataclasses import dataclass, field


@dataclass
class Produit:
    nom: str
    prix: float
    quantite: int = 0
    tags: list[str] = field(default_factory=list)

    def __post_init__(self):
        if self.prix < 0 or self.quantite < 0:
            raise ValueError("Le prix et la quantité doivent être positifs ou nuls.")

    def valeur_totale(self) -> float:
        return self.prix * self.quantite


if __name__ == "__main__":
    p1 = Produit("Café", 5.5, 10, ["boisson", "chaud"])
    p2 = Produit("Café", 5.5, 10, ["boisson", "chaud"])
    print(p1)
    print(p1 == p2)
    print(p1.valeur_totale())

    p3 = Produit("Thé", 3.0)
    p4 = Produit("Jus", 4.0)
    p3.tags.append("chaud")
    print(p3.tags, p4.tags)  # les listes sont indépendantes