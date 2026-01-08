import sys
class Solution:
    DictTache={}
    def AfficherMenu(self):
        print("--------------Menu-----------------")
        print("1. Ajouter une tâche")
        print("2. Afficher les tâches")
        print("3. Marquer une tâche comme terminée")
        print("4. Supprimer une tâche")
        print("5. Quitter")

    def AjouterTache(self,tache:str, DictTache: dict)->dict:
        DictTache[tache]="Non_faite"
        return DictTache
    
    def AfficherTache(self,Dict:dict):
        print("TACHE : STATUS")
        cmp=1
        for cle,val in Dict.items():
            print(f"{cmp}. {cle} : {val}")
            cmp=cmp+1
    
    def MarquerTache(self, tache:str, Dict:dict):
        #methode en mode console
        """self.AfficherTache(self.DictTache) 
        tacheTermine= int(input("entrer le numero de la tache terminee :"))
        if tacheTermine != 0 and tacheTermine < len(self.DictTache)+1:
            cle=list(self.DictTache.keys())[tacheTermine-1]
            self.DictTache[cle]="faite"
            print("la tache est bien marquee comme termine!")
        else:
            print("invalide option") 
            self.MarquerTache() """
        #en mode application web
        Dict[tache]="faite"
        return Dict


    def SupprimerTache(self,tache:str, Dict:dict):
        #mode console
        """self.AfficherTache(self.DictTache) 
        tacheSupr= int(input("entrer le numero de la tache a supprimee :"))
        if tacheSupr != 0 and tacheSupr < len(self.DictTache)+1:
            cle=list(self.DictTache.keys())[tacheSupr-1]
            self.DictTache.pop(cle)
            print("Tache supprimee avec succes !") 
        else:
            print("option invalide")
            self.SupprimerTache()"""
        #mode application web
        Dict.pop(tache)
        return Dict

    
    def VerifierOption(self):
        
        option=int(input("Choisissez une option :"))
        match option:
            case 1: 
                tache = input("Entrez la tâche :")
                DictTache=self.AjouterTache(tache,self.DictTache)
                print("Tache ajoutee avec succes!")
                self.AfficherMenu()
                self.VerifierOption()
            case 2: 
                self.AfficherTache(self.DictTache)
                self.AfficherMenu()
                self.VerifierOption() 
            case 3:
                self.MarquerTache()
                self.AfficherMenu()
                self.VerifierOption() 

            case 4: 
                self.SupprimerTache()
                self.AfficherMenu()
                self.VerifierOption() 
            case 5: sys.exit()
            case _: 
                print("option invalide")
                self.AfficherMenu()
                self.VerifierOption()



