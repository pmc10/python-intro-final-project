# Book Explorer - Final Project (Part I)

A Python Command-Line Interface (CLI) tool that queries the public Open Library API to search for books by author, title, or subject and filter them by publication decade.

## API Used
- **Open Library Search API:** `https://openlibrary.org` + `/search.json` (No API key required).

## Installation & Setup
1. Clone this repository and navigate into the project folder.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the main application:
   ```bash
   python main.py
   ```

## Running Tests
To run the unit tests with `pytest` (without making live API calls):
```bash
pytest
```

## CLI Features
- **Option 1:** Search books by author name.
- **Option 2:** Search books by book title.
- **Option 3:** Search books by subject and filter results by publication decade.
