
# Contact Extractor

This project was developed as the final project of the AIM Academy Summer Program.

## Project Overview

Contact Extractor is a Python application that reads a TXT file and extracts valid email addresses and Iranian phone numbers using Regular Expressions (Regex).

## Features

- Read text files.
- Extract valid email addresses.
- Extract valid Iranian phone numbers.
- Display extracted contacts and their total counts.
- Export extracted contacts to an Excel file.
- Remove extracted contacts from the original text file after successful export.
- Handle errors using try-except.

## Technologies

- Python
- Regular Expressions (re)
- OpenPyXL

## Project Structure

```text
Contact-Extractor/
├── src/
│   ├── cleaner.py
│   ├── extractor.py
│   ├── file_handler.py
│   ├── main.py
│   ├── report.py
│   └── excel_exporter.py
├── test/
├── output/
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Install the required library:

```bash
pip install -r requirements.txt
```

## How to Run

From the project root directory, run:

```bash
python -m src.main
```

Enter the path of your TXT file when prompted.

## How to Test

Run the unit tests using:

```bash
python -m unittest discover -s test -v
```

## Output

Extracted contacts are saved in:

`output/contacts.xlsx`

The Excel file contains two columns: `Type` and `Value`.

After a successful Excel export, the extracted contacts are removed from the original TXT file while the remaining text is preserved.

## Team Members

- Armita Jafari
- Maryam Khorsandi


