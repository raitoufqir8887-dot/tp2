"""Exercice 1 : encapsulation d'un compte bancaire (avec extensions)."""


class CompteBancaire:
    def __init__(self, titulaire, solde_initial=0):
        if solde_initial < 0:
            raise ValueError("Le solde initial ne peut pas être négatif.")
        self._titulaire = titulaire      # protégé (convention)
        self.__solde = solde_initial     # privé (nom transformé par Python)
        self._operations = []            # extension : historique

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._operations.append(("dépôt", montant))
        else:
            print("Montant invalide.")

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._operations.append(("retrait", montant))
        else:
            print("Fonds insuffisants ou montant invalide.")

    @property
    def solde(self):
        """Solde en lecture seule."""
        return self.__solde

    @property
    def operations(self):
        """Copie de l'historique, pour qu'il ne soit pas modifiable de l'extérieur."""
        return list(self._operations)

    def __str__(self):
        return f"Titulaire : {self._titulaire}, Solde : {self.solde} €"


class CompteEpargne(CompteBancaire):
    def __init__(self, titulaire, solde_initial=0, taux=0.03):
        super().__init__(titulaire, solde_initial)
        self.taux = taux  # taux d'intérêt annuel (0.03 = 3 %)

    def calculer_interet(self):
        """Intérêt annuel sur le solde actuel (sans l'ajouter au compte)."""
        return self.solde * self.taux


if __name__ == "__main__":
    compte = CompteBancaire("Ali", 1000)
    compte.deposer(200)
    compte.retirer(150)
    print(compte)
    print("Solde accessible (lecture) :", compte.solde)

    print("Historique :", compte.operations)
    epargne = CompteEpargne("Sara", 2000, 0.03)
    print("Intérêt annuel :", epargne.calculer_interet(), "€")

    # Tentative de modification directe : l'erreur est attendue
    compte.solde = 500
