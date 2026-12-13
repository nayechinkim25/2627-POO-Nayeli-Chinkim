def registrar_mascota(numero: int) -> tuple[str, str, int]:
    """Solicita los datos de una mascota y los devuelve."""
    print(f"\n===== REGISTRO DE MASCOTA {numero} DE 4 =====")
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota: "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingrese una edad válida usando números enteros.")

    return nombre, especie, edad


def mostrar_informacion(nombre: str, especie: str, edad: int) -> None:
    """Muestra de forma organizada los datos registrados."""
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} años")


def main() -> None:
    # El programa tradicional utiliza funciones y variables, sin clases.
    for numero in range(1, 5):
        nombre, especie, edad = registrar_mascota(numero)
        mostrar_informacion(nombre, especie, edad)


if __name__ == "__main__":
    main()
