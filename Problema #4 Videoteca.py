
# ==============================================================================
# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA
# Problema 4: Videoteca Digital
# ==============================================================================

def contar_titulos_criterios(matriz_catalogo, umbral_calificacion, ano_limite):

    conteo = 0
    titulos_cumplen = []

    for pelicula in matriz_catalogo:
        titulo = pelicula[0]
        ano = pelicula[1]
        calificacion = pelicula[2]
        genero = pelicula[3]

        if calificacion >= umbral_calificacion and ano >= ano_limite:
            conteo += 1
            titulos_cumplen.append(pelicula)

    return conteo, titulos_cumplen


def mostrar_informe(total, lista_cumplen, umbral, ano_limite):

    print("=" * 65)
    print("        INFORME DE EVALUACIÓN DE CATÁLOGO - VIDEOTECA DIGITAL")
    print("=" * 65)
    print("Criterios de Búsqueda:")
    print(f" - Calificación mínima: {umbral}")
    print(f" - Año de lanzamiento mínimo: {ano_limite}")
    print("-" * 65)
    print(f"RESULTADO: Total de títulos que cumplen ambos criterios: {total}")
    print("-" * 65)

    if total > 0:
        print("Detalle de títulos seleccionados:")

        for idx, item in enumerate(lista_cumplen, 1):
            print(f"{idx}. {item[0]} | Año: {item[1]} | Calificación: {item[2]}/10 | Género: {item[3]}")

    else:
        print("Ningún título cumple con los criterios establecidos.")

    print("=" * 65)


def main():

    catalogo_videoteca = [
        ["Inception", 2010, 8.8, "Ciencia Ficción"],
        ["Interstellar", 2014, 8.6, "Ciencia Ficción"],
        ["Parasite", 2019, 8.5, "Drama/Thriller"],
        ["The Dark Knight", 2008, 9.0, "Acción"],
        ["Spider-Man: Across the Spider-Verse", 2023, 8.7, "Animación"],
        ["Oppenheimer", 2023, 8.9, "Biografía/Drama"],
        ["Dune: Part Two", 2024, 8.6, "Aventura/Ciencia Ficción"],
        ["Avatar", 2009, 7.8, "Acción/Aventura"]
    ]

    UMBRAL_CALIFICACION = 8.5
    ANO_LIMITE = 2015

    total_cumplen, lista_cumplen = contar_titulos_criterios(
        catalogo_videoteca, UMBRAL_CALIFICACION, ANO_LIMITE
    )

    mostrar_informe(
        total_cumplen,
        lista_cumplen,
        UMBRAL_CALIFICACION,
        ANO_LIMITE
    )


if __name__ == "__main__":
    main()
