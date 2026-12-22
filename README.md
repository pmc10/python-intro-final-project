- **Option 4:** Search books and export cleaned records to a timestamped CSV file.

## Data Cleaning Decisions

For the CSV export, I included only four structured fields (`title`, `author`, `first_publish_year`, and `subject`), leaving out nested metadata such as edition keys or cover IDs that are not useful in a flat spreadsheet. Records missing a valid `title` (or containing `"N/A"`) are skipped entirely because an untitled book cannot be meaningfully identified. When `author_name` is missing or empty, I fill a default value of `"Unknown"` rather than discarding the book, and I join multiple authors from the API list into a single comma-separated string. Finally, `first_publish_year` is coerced into an `int` (defaulting to `0` if missing, non-numeric, or negative) to guarantee consistent numeric data types across all exported rows.

## Demo Video
https://youtu.be/F80WjPVuNdw