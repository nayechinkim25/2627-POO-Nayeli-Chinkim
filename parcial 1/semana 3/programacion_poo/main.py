from mascota import Mascota


def main() -> None:
    # Cada objeto reúne los datos y comportamientos de una mascota.
    mascota_uno = Mascota("Luna", "Perro", 3)
    mascota_dos = Mascota("Michi", "Gato", 2)
    mascota_tres = Mascota("Pipo", "Pájaro", 1)
    mascota_cuatro = Mascota("Nube", "Gato", 4)

    for mascota in (mascota_uno, mascota_dos, mascota_tres, mascota_cuatro):
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


if __name__ == "__main__":
    main()
