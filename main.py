import requests

BASE_URL = "https://openlibrary.org" + "/search.json"


def fetch_books(query_type, query_value):
    """Obtiene libros desde la API pública de Open Library usando parámetros."""
    params = {query_type: query_value, "limit": 25}

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get("docs", [])
    except requests.exceptions.ConnectionError:
        print("\n[Error] No se pudo conectar a internet o al servidor de Open Library.")
        return []
    except requests.exceptions.Timeout:
        print("\n[Error] La solicitud tardó demasiado tiempo en responder.")
        return []
    except requests.exceptions.RequestException as error:
        print(f"\n[Error] Ocurrió un problema al consultar la API: {error}")
        return []


def process_data(raw_records):
    """Transforma los datos crudos de la API en una lista de diccionarios limpios."""
    if not raw_records or not isinstance(raw_records, list):
        return []

    cleaned_books = []
    for item in raw_records:
        if not isinstance(item, dict):
            continue

        authors = item.get("author_name")
        if isinstance(authors, list) and len(authors) > 0:
            author_name = authors[0]
        else:
            author_name = "Autor desconocido"

        subjects = item.get("subject")
        if isinstance(subjects, list) and len(subjects) > 0:
            main_subject = subjects[0]
        else:
            main_subject = "Sin tema"

        book = {
            "title": item.get("title", "Sin título"),
            "author": author_name,
            "first_publish_year": item.get("first_publish_year", 0),
            "subject": main_subject,
        }
        cleaned_books.append(book)

    return cleaned_books


def filter_by_decade(books, decade_start):
    """Filtra una lista procesada de libros por década (ej. 1990 -> 1990-1999)."""
    filtered = []
    for book in books:
        year = book.get("first_publish_year", 0)
        if isinstance(year, int) and decade_start <= year < decade_start + 10:
            filtered.append(book)
    return filtered


def display_books(books):
    """Muestra los libros de forma ordenada en la terminal."""
    if not books:
        print("\nNo se encontraron libros con esos criterios.")
        return

    print(f"\n--- Se encontraron {len(books)} libro(s) ---")
    for book in books[:10]:
        year_text = book["first_publish_year"] if book["first_publish_year"] else "Año desconocido"
        print(
            f"Título: {book['title']} | Autor: {book['author']} | "
            f"Año: {year_text} | Tema: {book['subject']}"
        )
    if len(books) > 10:
        print(f"... y {len(books) - 10} resultados más.")


def main():
    """Interfaz de línea de comandos (CLI) para buscar y filtrar libros."""
    print("=== Explorador de Libros - Open Library ===")

    while True:
        print("\nOpciones disponibles:")
        print("1. Buscar libros por autor (ej. Tolkien, Austen, Garcia Marquez)")
        print("2. Buscar libros por título (ej. Dune, Harry Potter)")
        print("3. Buscar por tema y filtrar por década (ej. fantasy, 1990)")
        print("4. Salir")

        choice = input("Elige una opción (1-4): ").strip()

        if choice == "1":
            author = input("Escribe el nombre del autor: ").strip()
            if not author:
                print("Por favor, escribe un nombre de autor válido.")
                continue
            raw_data = fetch_books("author", author)
            books = process_data(raw_data)
            display_books(books)

        elif choice == "2":
            title = input("Escribe el título del libro: ").strip()
            if not title:
                print("Por favor, escribe un título válido.")
                continue
            raw_data = fetch_books("title", title)
            books = process_data(raw_data)
            display_books(books)

        elif choice == "3":
            subject = input("Escribe un tema en inglés (ej. fantasy, science, history): ").strip()
            if not subject:
                print("Por favor, escribe un tema válido.")
                continue
            decade_input = input("Escribe el año de inicio de la década (ej. 1950, 1990, 2000): ").strip()
            if not decade_input.isdigit() or len(decade_input) != 4:
                print("Década inválida. Debes escribir un año de 4 dígitos (ej. 1990).")
                continue

            decade_start = int(decade_input)
            raw_data = fetch_books("subject", subject)
            books = process_data(raw_data)
            filtered_books = filter_by_decade(books, decade_start)
            display_books(filtered_books)

        elif choice == "4":
            print("¡Hasta luego!")
            break

        else:
            print("Opción inválida. Por favor escribe un número del 1 al 4.")


if __name__ == "__main__":
    main()
