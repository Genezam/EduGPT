from src.edugpt.corpus import (
    show_books,
    build_corpus,
    show_corpus_information
)


def show_menu():

    while True:

        print("\n==============================")
        print("         EDU GPT")
        print("==============================")
        print("1. Mostrar libros")
        print("2. Construir corpus")
        print("3. Salir")

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            show_books()

        elif opcion == "2":
            corpus = build_corpus()
            show_corpus_information(corpus)

        elif opcion == "3":
            print("\nHasta luego.")
            break

        else:
            print("\nOpción no válida.")


if __name__ == "__main__":
    show_menu()