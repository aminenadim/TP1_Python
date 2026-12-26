class Convertisseur:
    taux_eur_dh = 10.9  # attribut de classe

    @staticmethod
    def est_montant_valide(montant: float) -> bool:
        """Ne dépend ni de l'instance ni de la classe."""
        return montant >= 0

    @classmethod
    def vers_dh(cls, euros: float) -> float:
        return euros * cls.taux_eur_dh

    @classmethod
    def depuis_dh(cls, dirhams: float) -> float:
        return dirhams / cls.taux_eur_dh

    @classmethod
    def changer_taux(cls, nouveau_taux: float) -> None:
        if nouveau_taux <= 0:
            raise ValueError("Le taux doit être positif.")
        cls.taux_eur_dh = nouveau_taux


class ConvertisseurBureau(Convertisseur):
    taux_eur_dh = 12.0


if __name__ == "__main__":
    print(f"{Convertisseur.vers_dh(100):.2f}")        # 1090.00
    print(f"{ConvertisseurBureau.vers_dh(100):.2f}")  # 1200.00

    Convertisseur.changer_taux(11.0)
    print(f"{Convertisseur.depuis_dh(110):.2f}")      # 10.00

    print(Convertisseur.est_montant_valide(-5))       # False