class Mascota:
    """Representa una mascota con sus datos y comportamientos."""

    def __init__(self, nombre: str, especie: str, edad: int) -> None:
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self) -> None:
        """Muestra los atributos de esta mascota."""
        print("\n===== INFORMACIÓN DE LA MASCOTA =====")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} años")

    def hacer_sonido(self) -> None:
        """Muestra un sonido de acuerdo con la especie."""
        especie = self.especie.strip().lower()
        if especie == "perro":
            sonido = "¡Guau!"
        elif especie == "gato":
            sonido = "¡Miau!"
        elif especie in ("pajaro", "pájaro"):
            sonido = "¡Pio pio!"
        else:
            sonido = "La mascota emite un sonido."

        print(f"{self.nombre} dice: {sonido}")


