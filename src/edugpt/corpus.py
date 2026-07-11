from config import BOOKS_DIR, PROCESSED_DIR


def find_books():
    """
    Busca todos los archivos .txt dentro de data/books
    """

    books = list(BOOKS_DIR.glob("*.txt"))

    return books



def show_books():

    books = find_books()

    print("\n===== LIBROS ENCONTRADOS =====\n")

    if len(books) == 0:
        print("No se encontraron libros.")
        return

    for book in books:
        print(book.name)

    print(f"\nTotal de libros: {len(books)}")



def read_books():

    corpus = ""

    books = find_books()

    for book in books:

        with open(book, "r", encoding="utf-8") as file:
            corpus += file.read()
            corpus += "\n"

    return corpus



def save_corpus(corpus):

    PROCESSED_DIR.mkdir(exist_ok=True)

    output = PROCESSED_DIR / "corpus.txt"

    with open(output, "w", encoding="utf-8") as file:
        file.write(corpus)

    print("\nCorpus guardado correctamente.")



def build_corpus():

    corpus = read_books()

    save_corpus(corpus)

    return corpus



def show_corpus_information(corpus):

    books = find_books()

    characters = len(corpus)

    lines = corpus.count("\n")

    words = len(corpus.split())

    print("\n===== ESTADÍSTICAS DEL CORPUS =====")

    print(f"Libros      : {len(books)}")
    print(f"Caracteres  : {characters}")
    print(f"Líneas      : {lines}")
    print(f"Palabras    : {words}")