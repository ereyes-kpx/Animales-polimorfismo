from animal import animal

class Perro(animal):
    def __init__(self,edad,especie,sonido, raza):
        super().__init__(edad, especie, sonido)
        self.raza = raza
        print (f"El animal es un {self.especie} de raza {self.raza}")

    def dice(self):
        print(f"{self.sonido.upper} (es un {self.especie} de raza {self.raza})")

