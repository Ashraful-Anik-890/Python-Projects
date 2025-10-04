# HTML to PDF Converter

This Python script allows you to convert an HTML file to a PDF using a graphical interface.

## Features
- Select an HTML file using a file dialog
- Choose where to save the resulting PDF
- Simple success/error messages

## Requirements
- Python 3.x
- [pdfkit](https://pypi.org/project/pdfkit/)
- [wkhtmltopdf](https://wkhtmltopdf.org/downloads.html)
- tkinter (usually included with Python)

## Installation
1. Install Python 3.x from [python.org](https://www.python.org/).
2. Install pdfkit:
   ```sh
   pip install pdfkit
   ```
3. Download and install [wkhtmltopdf](https://wkhtmltopdf.org/downloads.html) for Windows.
   - Add the `bin` folder (where `wkhtmltopdf.exe` is) to your system PATH, or update the script's `WKHTMLTOPDF_PATH` variable with the full path to `wkhtmltopdf.exe`.

## Usage
1. Run the script:
   ```sh
   python HTMLtoPDF.py
   ```
2. A file dialog will appear. Select your HTML file.
3. Choose where to save the PDF file.
4. A message will confirm when the PDF is created.

## Troubleshooting
- If you see an error about `wkhtmltopdf` not found, make sure you have installed it and the path is correct in the script.
- If you update your PATH, restart your terminal or computer.

## License
This project is provided for educational purposes.
