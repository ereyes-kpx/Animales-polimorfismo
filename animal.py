#autor : Samuel Esteban Reyes Uribe

class animal:
    def __init__(self, edad, especie, sonido):
        self.edad = edad
        self.especie = especie
        self.sonido = sonido
        print(f"Se ha creado un {self.especie} con {self.edad} años")

    def Dice(self):
        print (f"El {self.especie} ha hecho: {self.sonido}")

    def Come(self):
        print (f"El {self.especie} ha comido")