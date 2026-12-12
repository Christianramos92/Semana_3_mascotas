class Mascota:

    def __init__(self, nombre, especie, edad ):
        self.nombre = nombre
        self. especie = especie
        self. edad = edad

    def mostrar_informacion(self):
        unidad = "año" if self.edad == 1 else "años"
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} {unidad}")

    def hacer_sonido(self):
        especie_limpia = self.especie.strip().lower()
        if especie_limpia == "perro":
            sonido = "¡Guau, guau!"
        elif especie_limpia == "gato":
            sonido = "¡Miau!"
        elif especie_limpia in ("ave", "pájaro", "pajaro"):
            sonido = "¡Pío, pío!"
        else:
            sonido = "Hacer un sonido característico"
        print(f"Sonido : {sonido}")




