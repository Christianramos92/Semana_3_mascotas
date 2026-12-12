# Programación 1: Gestión básica de mascotas utilizando Programación Tradicional.
# Organiza la solución mediante funciones y variables, sin usar clases ni objetos.

def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ) (ej. perro, gato, ave): ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota (en años): "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente nuevamente. ")
            else:
                break
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número entero. ")
    return nombre, especie, edad
def mostrar_mascota(nombre, especie, edad):
    """Muestra la información registrada de la mascota de forma organizada. """
    print("\n--- Información registrada de la mascota (Programación Tradicional) ---")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} {'año' if edad == 1 else 'años'}")
    print("------------------------------------------------------------------\n")

def main():
    """Función principal que coordina el registro y la visualización."""
    print("=== Registro de Mascota - Enfoque Tradicional ===")
    nombre, especie, edad = registrar_mascota()
    mostrar_mascota(nombre, especie, edad)

if __name__ == "__main__":
        main()