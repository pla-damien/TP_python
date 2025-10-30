from abc import ABC,abstractmethod
from enum import Enum

#Créer 2 exceptions personnalisé : DocumentDejaEmprunteException et DocumentNonEmprunteException
class DocumentDejaEmprunteException(Exception):
    pass
class DocumentNonEmprunteException(Exception):
    pass


class Document(ABC):
    nb_document = 0
    def __init__(self,titre:str,anneePublication:int):
        self.titre = titre
        self.anneePublication = anneePublication
        # nb_document += 1

    @abstractmethod
    def afficher_infos(self):
        return f"Le titre est {self.titre:} et l'année de publication est {self.anneePublication}"
    @classmethod
    def affiche_nbdocuments(cls):
        print(f"Il a actuelement {Document.nb_document}.")

class Empruntable(ABC):
    def __init__(self,est_emprunte):
        self.est_emprunte = est_emprunte

    @abstractmethod
    def emprunter(self):
        pass

    @abstractmethod
    def rendre(self):
        pass   

class Consultable(ABC):
    @abstractmethod
    def consulter(self):
        print("Vous consultez ce document")


class Genre(Enum):
    ROMAN = 1
    SCIENCE = 2 
    FANTASTIQUE = 3
    THRILLER = 4

class Livre(Document,Empruntable,Consultable):
    def __init__(self,titre:str,annee_publi:int,auteur:str,nb_page:int,genre:Genre,est_emprunte=False):
        super().__init__(titre,annee_publi)
        Empruntable.__init__(self,est_emprunte)
        self.auteur = auteur
        self.nb_page=nb_page
        self.genre = genre
    
    def afficher_infos(self):
        return f"{self.titre} parue en {self.anneePublication} avec {self.nb_page} page du genre : {self.genre.name}"

    def emprunter(self):
        try:
            if self.est_emprunte:
                raise DocumentDejaEmprunteException("Le Document est deja emprunté")
        except DocumentDejaEmprunteException as e:
            print(e)
        else:
            print(f"Vous empruntez le Document : {self.titre}")
            self.est_emprunte = True

    def rendre(self):
        try:
            if self.est_emprunte == False:
                raise DocumentNonEmprunteException("Le Document n'est pas emprunté")
        except DocumentNonEmprunteException as e:
            print(e)        
        else:
            print(f"Vous rendez le Document : {self.titre}")
            self.est_emprunte = False
    
            

    def consulter(self):
        print(f"Vous consultez : {self.titre}")

    @staticmethod
    def constructeur(titre:str,auteur:str,genre:Genre,nb_page=100,annee_publi=0,est_emprunte=False):
        Livre.__init__(titre,annee_publi,auteur,nb_page,genre,est_emprunte)

    @staticmethod
    def compte_pages(liste_livre:list):
        nb_page = 0
        for livre in liste_livre:
            nb_page = nb_page + livre.nb_page
    

class Magazine(Document,Consultable):
    def __init__(self,titre:str,annePublication:int,numero:int):
        super.__init__(titre,annePublication)
        self.numero = numero

    def consulter(self):
        print(f"Vous consultez : {self.titre}")


def menu():
    while True:
        print("=====MENU=====")
        print("1.Choisir un livre à emprunter")
        print("2.Choisir un livre à rendre")
        print("3.Afficher les livres")
        print("4.Quitter")
        choix = int(input("Votre choix : "))
        match choix:
            case 1 :
                afficher_livre(liste_livre)
                choix=int(input("Votre choix : "))
                liste_livre[choix].emprunter()
            case 2 :
                afficher_livre(liste_livre)
                choix=int(input("Votre choix : "))
                liste_livre[choix].rendre()
            case 3 :
                afficher_livre(liste_livre)
            case 4 : 
                break
            case _ :
                print("Caractère inconnu")

def afficher_livre(liste_livre):
    for i in range(len(liste_livre)):
        print( f"{i}.{liste_livre[i].afficher_infos()}")







liste_livre = []
liste_livre.append(Livre("HP1",2001,"JKR",500,Genre.FANTASTIQUE,False))
liste_livre.append(Livre("Seigneur des anneaux",1960,"RRT",2000,Genre.THRILLER,False))
liste_livre.append(Livre("Les Miserables",1930,"Hugo",1500,Genre.FANTASTIQUE,False))
liste_livre.append(Livre("Septs Soeur",2020,"DOE",800,Genre.ROMAN,False))
menu()
