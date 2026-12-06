# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA
# Estudiante: Alex Jacob Acosta Orozco
# Problema 4: Catálogo de Videoteca Digital


def contar_titulos_destacados(catalogo, calificacion_minima, anio_limite):
    """
    Cuenta cuántos títulos del catálogo cumplen simultáneamente con tener
    una calificación mayor o igual al umbral y un año de lanzamiento mayor o igual al límite.
    """
    contador = 0
    titulos_cumplen = []

    for pelicula in catalogo:
        titulo = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]
        genero = pelicula[3]

        # Lógica de negocio: cumplir ambos criterios simultáneamente
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1
            titulos_cumplen.append(pelicula)

    return contador, titulos_cumplen


def mostrar_catalogo(catalogo):
    """Muestra en pantalla todos los registros de la matriz."""
    print("=" * 68)
    print(f"{'TÍTULO':<28} {'AÑO':<8} {'CALIFICACIÓN':<15} {'GÉNERO':<15}")
    print("=" * 68)
    for item in catalogo:
        print(f"{item[0]:<28} {item[1]:<8} {item[2]:<15} {item[3]:<15}")
    print("=" * 68)


def main():
    # Matriz con al menos 7 títulos: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    catalogo_videoteca = [
        ["Dune: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["Oppenheimer", 2023, 8.6, "Drama Histórico"],
        ["Interestelar", 2014, 9.0, "Ciencia Ficción"],
        ["Spider-Man: Across", 2023, 8.7, "Animación"],
        ["Matrix", 1999, 8.7, "Acción"],
        ["Misión Imposible 7", 2023, 7.7, "Acción"],
        ["The Batman", 2022, 7.9, "Suspenso"],
        ["Robot Salvaje", 2024, 8.5, "Animación"],
    ]

    print("--- SISTEMA DE CONSULTA DE VIDEOTECA DIGITAL ---\n")
    mostrar_catalogo(catalogo_videoteca)

    # Entrada de criterios por teclado con validación básica
    try:
        umbral_calificacion = float(
            input("\nIngrese la calificación mínima requerida (1 a 10): ")
        )
        anio_establecido = int(
            input("Ingrese el año de lanzamiento mínimo requerido: ")
        )

        # Llamado a la función principal
        total, lista_filtrada = contar_titulos_destacados(
            catalogo_videoteca, umbral_calificacion, anio_establecido
        )

        # Salida de resultados
        print("\n--- RESULTADOS DE LA BÚSQUEDA ---")
        print(
            f"Criterios: Calificación >= {umbral_calificacion} y Año >= {anio_establecido}"
        )
        print(
            f"Número total de títulos que cumplen con ambos criterios: {total}"
        )

        if total > 0:
            print("\nTítulos encontrados:")
            for t in lista_filtrada:
                print(f" - {t[0]} ({t[1]}) | Calificación: {t[2]} | Género: {t[3]}")

    except ValueError:
        print("\nError: Por favor ingrese valores numéricos válidos.")


if __name__ == "__main__":
    main()