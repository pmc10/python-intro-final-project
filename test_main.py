from main import process_data, filter_by_decade, clean_data

SAMPLE_OPEN_LIBRARY_DATA = [
    {
        "title": "The Hobbit",
        "author_name": ["J.R.R. Tolkien"],
        "first_publish_year": 1937,
        "subject": ["Fantasy"],
    },
    {
        "title": "Book With Missing Fields",
    },
    {
        "title": "Harry Potter and the Philosopher's Stone",
        "author_name": ["J.K. Rowling"],
        "first_publish_year": 1997,
        "subject": ["Magic"],
    },
]


def test_process_data_complete_record():
    """Verifica todos los campos de un registro completo."""
    result = process_data(SAMPLE_OPEN_LIBRARY_DATA)
    assert len(result) == 3
    assert result[0]["title"] == "The Hobbit"
    assert result[0]["author"] == "J.R.R. Tolkien"
    assert result[0]["first_publish_year"] == 1937
    assert result[0]["subject"] == "Fantasy"


def test_process_data_missing_fields():
    """Verifica que el programa no falle si faltan campos en un registro."""
    result = process_data(SAMPLE_OPEN_LIBRARY_DATA)
    assert result[1]["title"] == "Book With Missing Fields"
    assert result[1]["author"] == "Autor desconocido"
    assert result[1]["first_publish_year"] == 0
    assert result[1]["subject"] == "Sin tema"


def test_process_data_empty_or_failed_request():
    """Verifica el comportamiento cuando la API falla y devuelve lista vacía."""
    assert process_data([]) == []
    assert process_data(None) == []


def test_filter_by_decade():
    """Verifica la lógica de filtrado por década de la herramienta CLI."""
    processed = process_data(SAMPLE_OPEN_LIBRARY_DATA)
    nineties_books = filter_by_decade(processed, 1990)
    assert len(nineties_books) == 1
    assert nineties_books[0]["title"] == "Harry Potter and the Philosopher's Stone"


# --- Pruebas de la Semana 11 (Opción B: Limpieza de Datos) ---


def test_clean_data_skips_missing_or_invalid_titles():
    """Verifica que se omitan libros sin título, vacíos o con marcador 'N/A'."""
    records = [
        {"title": "", "author_name": ["Author A"], "first_publish_year": 2000},
        {"title": "   ", "author_name": ["Author B"], "first_publish_year": 2001},
        {"title": "N/A", "author_name": ["Author C"], "first_publish_year": 2002},
        {"author_name": ["Author D"], "first_publish_year": 2003},
        {"title": "Valid Book", "author_name": ["Author E"], "first_publish_year": 2004},
    ]
    cleaned = clean_data(records)
    assert len(cleaned) == 1
    assert cleaned[0]["title"] == "Valid Book"


def test_clean_data_normalizes_authors():
    """Verifica unión de múltiples autores y valor por defecto 'Unknown' si falta."""
    records = [
        {"title": "Co-authored Book", "author_name": ["Neil Gaiman", "Terry Pratchett"]},
        {"title": "Anonymous Book"},
        {"title": "Empty Author List", "author_name": []},
    ]
    cleaned = clean_data(records)
    assert cleaned[0]["author"] == "Neil Gaiman, Terry Pratchett"
    assert cleaned[1]["author"] == "Unknown"
    assert cleaned[2]["author"] == "Unknown"


def test_clean_data_coerces_and_validates_year():
    """Verifica conversión de año en texto a entero y manejo de años inválidos o negativos."""
    records = [
        {"title": "String Year", "first_publish_year": "1984"},
        {"title": "Invalid Year", "first_publish_year": "Unknown"},
        {"title": "Negative Year", "first_publish_year": -150},
        {"title": "Missing Year"},
    ]
    cleaned = clean_data(records)
    assert cleaned[0]["first_publish_year"] == 1984
    assert cleaned[1]["first_publish_year"] == 0
    assert cleaned[2]["first_publish_year"] == 0
    assert cleaned[3]["first_publish_year"] == 0


def test_clean_data_normalizes_subject():
    """Verifica que se extraiga el primer tema o se asigne 'General' si falta."""
    records = [
        {"title": "Book With Subjects", "subject": ["Science Fiction", "Space"]},
        {"title": "Book Without Subject"},
    ]
    cleaned = clean_data(records)
    assert cleaned[0]["subject"] == "Science Fiction"
    assert cleaned[1]["subject"] == "General"


def test_clean_data_empty_input():
    """Verifica que una entrada vacía o nula devuelva una lista vacía sin fallar."""
    assert clean_data([]) == []
    assert clean_data(None) == []