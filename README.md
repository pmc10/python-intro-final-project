# Open Library Book Explorer (CLI)

## Project Description
A Python command-line interface (CLI) application that connects to the public **Open Library Search API** (`https://openlibrary.org`) to search, filter, clean, and export book records. This project includes Part 1 (API integration, data processing, filtering, and unit testing) and Part 2 (**Option B: Data Cleaning and CSV Export**).

## Setup and Installation
1. Clone the repository and navigate to the project folder:
   ```bash
   git clone https://github.com/pmc10/python-intro-final-project.git
   cd python-intro-final-project
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows Git Bash
   ```
3. Install the required third-party dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run the Application
Run the main program from the terminal:
```bash
python main.py
```

### CLI Menu Walkthrough
When the program starts, select an option from `1` to `5`:
- **Option 1:** Search books by **author** (e.g., `Tolkien`, `Austen`, `Garcia Marquez`) and display formatted results.
- **Option 2:** Search books by **title** (e.g., `Dune`, `Harry Potter`) and display formatted results.
- **Option 3:** Search books by **subject** (e.g., `fantasy`, `history`) and filter them by a specific **decade** (e.g., `1990`).
- **Option 4 (Extension B):** Search books by author or subject, clean the records, and export them to a timestamped CSV file (`books_export_YYYYMMDD_HHMMSS.csv`).
- **Option 5:** Exit the application.

## Running Unit Tests
Run `pytest` in the terminal to execute all unit tests for data processing, decade filtering, data cleaning, and CSV export:
```bash
pytest
```

## Selected Extension: Option B (Data Cleaning & CSV Export)
For Part 2 of the final project, I selected **Option B** to implement automated data cleaning (`clean_data`) and CSV file generation (`export_to_csv`) using Python's `csv` and `datetime` standard libraries.

### Data Cleaning Decisions
For the CSV export, I included only four structured fields (`title`, `author`, `first_publish_year`, and `subject`), leaving out nested metadata such as edition keys or cover IDs that are not useful in a flat spreadsheet. Records missing a valid `title` (or containing `"N/A"`) are skipped entirely because an untitled book cannot be meaningfully identified. When `author_name` is missing or empty, I fill a default value of `"Unknown"` rather than discarding the book, and I join multiple authors from the API list into a single comma-separated string. Finally, `first_publish_year` is coerced into an `int` (defaulting to `0` if missing, non-numeric, or negative) to guarantee consistent numeric data types across all exported rows.

## Demo Video
- Part 2 Video Demonstration: https://youtu.be


## Demo Video
https://youtu.be/F80WjPVuNdw