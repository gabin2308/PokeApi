import math

class Pokemon:

    def __init__(self, dico):
        self.number = dico["Number"]
        self.name = dico["Name"]
        self.type1 = dico["Type_1"]
        self.generation = dico["Generation"]
        self.attack = dico["Attack"]
        self.defense = dico["Defense"]
        self.sp_atk = dico["Sp_Atk"]
        self.sp_def = dico["Sp_Def"]
        self.speed = dico["Speed"]
        self.hp = dico["HP"]
        # self.image_url = dico.get("Image_Url", "")  # Assurez-vous que la clé existe dans le dictionnaire   

    def getGlobalDefense(self):
        # calcul arbitraire sans réelle justification pour illustrer l'intérêt 
        # d'une instance de classe. Ici nous pouvons avoir des informations
        # différentes à la volée par le biais des méthodes
        return (self.defense + self.sp_def) * (math.log(self.hp + self.speed))

    def getGlobalAttack(self):
        return (self.attack + self.sp_atk) * (math.log(self.speed))

    def to_dict(self):
        """Convertir l'objet Pokemon en dictionnaire pour la sérialisation JSON"""
        return {
            "number": self.number,
            "name": self.name,
            "type_1": self.type1,
            "generation": self.generation,
            "attack": self.attack,
            "defense": self.defense,
            "sp_atk": self.sp_atk,
            "sp_def": self.sp_def,
            "speed": self.speed,
            "hp": self.hp,
            # "image_url": self.image_url
        }

