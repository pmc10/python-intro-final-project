import csv
from datetime import datetime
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


def clean_data(raw_records):
    """
    Limpia los registros crudos de la API de Open Library para exportarlos a CSV:
    - Omite registros que no tienen un título válido.
    - Combina múltiples autores en un texto separado por comas (o 'Unknown').
    - Convierte el año de publicación a entero (usa 0 si falta o no es numérico).
    - Normaliza el tema principal (usa 'General' si falta).
    """
    if not raw_records or not isinstance(raw_records, list):
        return []

    cleaned = []
    for record in raw_records:
        if not isinstance(record, dict):
            continue

        title = record.get("title")
        if not title or not str(title).strip() or str(title).strip().upper() == "N/A":
            continue

        authors_raw = record.get("author_name")
        if isinstance(authors_raw, list) and authors_raw:
            valid_authors = [str(a).strip() for a in authors_raw if str(a).strip()]
            author = ", ".join(valid_authors) if valid_authors else "Unknown"
        elif isinstance(authors_raw, str) and authors_raw.strip():
            author = authors_raw.strip()
        else:
            author = "Unknown"

        try:
            year_val = record.get("first_publish_year", 0)
            first_publish_year = int(year_val) if year_val is not None else 0
            if first_publish_year < 0:
                first_publish_year = 0
        except (ValueError, TypeError):
            first_publish_year = 0

        subjects_raw = record.get("subject")
        if isinstance(subjects_raw, list) and subjects_raw and str(subjects_raw[0]).strip():
            subject = str(subjects_raw[0]).strip()
        elif isinstance(subjects_raw, str) and subjects_raw.strip():
            subject = subjects_raw.strip()
        else:
            subject = "General"

        cleaned.append({
            "title": str(title).strip(),
            "author": author,
            "first_publish_year": first_publish_year,
            "subject": subject,
        })

    return cleaned


def export_to_csv(records, filename=None):
    """Exporta una lista de diccionarios limpios a un archivo CSV usando csv.DictWriter."""
    if not records:
        print("\nNo hay registros válidos para exportar a CSV.")
        return None

    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"books_export_{timestamp}.csv"

    fieldnames = ["title", "author", "first_publish_year", "subject"]

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    print(f"\n[Éxito] Se exportaron {len(records)} libros limpios al archivo: {filename}")
    return filename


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
    """Interfaz de línea de comandos (CLI) para buscar, filtrar y exportar libros."""
    print("=== Explorador de Libros - Open Library ===")

    while True:
        print("\nOpciones disponibles:")
        print("1. Buscar libros por autor (ej. Tolkien, Austen, Garcia Marquez)")
        print("2. Buscar libros por título (ej. Dune, Harry Potter)")
        print("3. Buscar por tema y filtrar por década (ej. fantasy, 1990)")
        print("4. Buscar libros y exportar resultados limpios a CSV")
        print("5. Salir")

        choice = input("Elige una opción (1-5): ").strip()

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
            query = input("Escribe un autor o tema para exportar a CSV (ej. Tolkien): ").strip()
            if not query:
                print("Por favor, escribe un término de búsqueda válido.")
                continue
            raw_data = fetch_books("q", query)
            cleaned_books = clean_data(raw_data)
            display_books(cleaned_books)
            export_to_csv(cleaned_books)

        elif choice == "5":
            print("¡Hasta luego!")
            break

        else:
            print("Opción inválida. Por favor escribe un número del 1 al 5.")


if __name__ == "__main__":
    main()



