"""Exercice 2 : composition entre Client et CompteBancaire (avec extensions)."""
from datetime import datetime
from itertools import count


class CompteBancaire:
    _identifiants = count(1)  # extension : identifiant unique

    def __init__(self, solde_initial=0.0):
        self.identifiant = next(CompteBancaire._identifiants)
        self.__solde = solde_initial
        self.__operations = []

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self.__noter("dépôt", montant)

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self.__noter("retrait", montant)

    def get_solde(self):
        return self.__solde

    def __noter(self, type_operation, montant):
        self.__operations.append((datetime.now(), type_operation, montant))

    def releve(self):
        """Extension : relevé des opérations avec horodatage."""
        lignes = [f"Relevé du compte n°{self.identifiant}"]
        for date, type_operation, montant in self.__operations:
            lignes.append(f"{date:%d/%m/%Y %H:%M:%S}  {type_operation:<8} {montant}€")
        lignes.append(f"Solde : {self.__solde}€")
        return "\n".join(lignes)


class Client:
    def __init__(self, nom):
        self.nom = nom
        self.comptes = [CompteBancaire()]  # composition : le client crée ses comptes

    @property
    def compte(self):
        """Compte principal."""
        return self.comptes[0]

    def ouvrir_compte(self, solde_initial=0.0):
        nouveau = CompteBancaire(solde_initial)
        self.comptes.append(nouveau)
        return nouveau

    def afficher(self):
        print(f"Client : {self.nom}, Solde : {self.compte.get_solde()}€")


if __name__ == "__main__":
    cli = Client("Yassir")
    cli.compte.deposer(300)
    cli.compte.retirer(50)
    cli.afficher()

    second = cli.ouvrir_compte(100.0)
    second.deposer(20)
    for compte in cli.comptes:
        print()
        print(compte.releve())
