from contact import Contact


class Carnet:
    def __init__(self):
        self.contacts: list[Contact] = []

    def ajouter(self, contact: Contact) -> None:
        self.contacts.append(contact)

    def chercher(self, nom_partiel: str) -> list[Contact]:
        """Retourne les contacts dont le nom contient la chaîne donnée."""
        recherche = nom_partiel.lower()
        return [c for c in self.contacts if recherche in c.nom.lower()]

    def __len__(self) -> int:
        return len(self.contacts)