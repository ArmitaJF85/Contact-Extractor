# Contact Extractor

This project was developed as the final project of the AIM Academy Summer B in collaboration with [Armita Jafari](https://github.com/ArmitaJF85) and [Maryam Khorsandi](https://github.com/MaryamKhorsandi).

## Project Overview

Contact Extractor is a Python command-line application that reads a UTF-8 `.txt` file, extracts email addresses and Iranian phone numbers using regular expressions, displays a readable report, and exports the results to Excel.

## Features

- Read a text file from a user-provided path.
- Extract valid-looking email addresses and supported Iranian mobile/landline numbers.
- Ignore short invalid phone strings, years, and time values.
- Display counts and complete lists of extracted contacts.
- Export contacts to `output/contacts.xlsx` with `Type` and `Value` columns.
- Remove contacts from the source text only after the Excel export succeeds.
- Preserve all non-contact text in the original file.
- Handle common input, file, and export errors.
- Run unit tests with Python's built-in `unittest` framework.

## Requirements

- Python 3.9 or newer
- `openpyxl`

## Project Structure

```text
Contact-Extractor/
├── src/
│   ├── cleaner.py
│   ├── excel_exporter.py
│   ├── extractor.py
│   ├── file_handler.py
│   ├── main.py
│   └── report.py
├── test/
│   ├── test_cleaner.py
│   ├── test_excel_exporter.py
│   ├── test_extractor.py
│   └── test_file_handler.py
├── output/
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

```bash
python -m pip install -r requirements.txt
```

## Run the Application

Run from the project root:

```bash
python -m src.main
```

Enter the path to a UTF-8 `.txt` file. The report is printed in the terminal and the workbook is saved to `output/contacts.xlsx`. After a successful Excel export, the extracted contacts are removed from the original text file. **Keep a backup if you need to preserve the original file.**

## Run Unit Tests

```bash
python -m unittest discover -s test -v
```

## Example

Input:

```text
General inquiries: info@example.com
Phone: 021-12345678
Mobile: 09123456789
Founded in 2015. Office hours: 8:00 to 16:00.
```

The report contains one email and two phone numbers. The year and times are not extracted. After a successful export, ordinary text and labels remain in the source file.

## Excel Output

The workbook contains two columns (`Type`, `Value`) and one row for each extracted contact.

## Team Members

- Armita Jafari — add the real GitHub profile URL in the first sentence above.
- Maryam Khorsandi — add the real GitHub profile URL in the first sentence above.
