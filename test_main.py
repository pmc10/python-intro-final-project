from main import process_data, filter_by_decade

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
