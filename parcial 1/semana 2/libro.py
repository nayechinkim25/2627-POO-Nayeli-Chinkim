class Libro:
    """Representa un libro del mundo real."""

    def __init__(self, titulo: str, autor: str, paginas: int) -> None:
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    def mostrar_informacion(self) -> str:
        """Retorna la información principal del libro."""
        return (
            f"Título: {self.titulo}\n"
            f"Autor: {self.autor}\n"
            f"Páginas: {self.paginas}"
        )

    def calcular_tiempo_lectura(self, paginas_por_hora: int) -> float:
        """Calcula las horas estimadas necesarias para leer el libro."""
        if paginas_por_hora <= 0:
            raise ValueError("Las páginas por hora deben ser mayores que cero.")

        return self.paginas / paginas_por_hora


def main() -> None:
    libro_uno = Libro("Cien años de soledad", "Gabriel García Márquez", 471)
    libro_dos = Libro("El principito", "Antoine de Saint-Exupéry", 96)

    libros = [libro_uno, libro_dos]

    for libro in libros:
        print(libro.mostrar_informacion())
        horas = libro.calcular_tiempo_lectura(30)
        print(f"Tiempo estimado de lectura: {horas:.1f} horas\n")


if __name__ == "__main__":
    main()
