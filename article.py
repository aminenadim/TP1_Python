class Article:
    def __init__(self, reference: str, designation: str, prix_ht: float, stock: int):
        if prix_ht < 0:
            raise ValueError("Le prix HT ne peut pas être négatif.")
        if stock < 0:
            raise ValueError("Le stock ne peut pas être négatif.")
        self.reference = reference
        self.designation = designation
        self.prix_ht = prix_ht
        self.stock = stock

    def valeur_stock(self) -> float:
        """Calcule la valeur totale du stock en HT."""
        return self.prix_ht * self.stock

    def ajouter_stock(self, quantite: int) -> None:
        """Ajoute une quantité au stock actuel."""
        if quantite < 0:
            raise ValueError("La quantité ajoutée ne peut pas être négative.")
        self.stock += quantite

    def __str__(self) -> str:
        return (f"[{self.reference}] {self.designation} - "
                f"Stock: {self.stock} - Prix HT: {self.prix_ht:.2f}€")


if __name__ == "__main__":
    a1 = Article("REF-001", "Clavier Mécanique", 89.99, 10)
    print(f"{a1.valeur_stock():.2f}")  # 899.90
    a1.ajouter_stock(5)
    print(a1)

    try:
        a1.ajouter_stock(-3)
    except ValueError as erreur:
        print(f"Erreur : {erreur}")