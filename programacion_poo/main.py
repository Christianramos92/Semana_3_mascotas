# Importamos la clase Mascota desde mascota.py
from mascota import Mascota

# Primer objeto de la clase Mascota
mascota_1 = Mascota("Toby", "perro", 3)
mascota_1.mostrar_informacion()
mascota_1.hacer_sonido()

print()  # Línea en blanco para separar las mascotas

# Segundo objeto de la clase Mascota
mascota_2 = Mascota("Milo", "gato", 2)
mascota_2.mostrar_informacion()
mascota_2.hacer_sonido()
