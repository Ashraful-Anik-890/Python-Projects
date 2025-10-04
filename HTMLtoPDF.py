
import pdfkit
import os
import tkinter as tk
from tkinter import filedialog, messagebox

WKHTMLTOPDF_PATH = r'C:\\Program Files\\wkhtmltopdf\\bin\\wkhtmltopdf.exe'  # Change if your path is different

def main():
    root = tk.Tk()
    root.withdraw()  # Hide the main window

    # Step 1: Select HTML file
    html_path = filedialog.askopenfilename(
        title="Select HTML file",
        filetypes=[("HTML files", "*.html;*.htm"), ("All files", "*.*")]
    )
    if not html_path:
        messagebox.showinfo("Cancelled", "No file selected.")
        return

    # Step 2: Choose where to save the PDF
    base_name = os.path.basename(html_path)
    name_without_ext = os.path.splitext(base_name)[0]
    default_pdf_name = f"Pdf_{name_without_ext}.pdf"
    pdf_path = filedialog.asksaveasfilename(
        title="Save PDF as",
        defaultextension=".pdf",
        initialfile=default_pdf_name,
        filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
    )
    if not pdf_path:
        messagebox.showinfo("Cancelled", "No save location selected.")
        return

    # Step 3: Convert HTML to PDF
    try:
        config = pdfkit.configuration(wkhtmltopdf=WKHTMLTOPDF_PATH)
        pdfkit.from_file(html_path, pdf_path, configuration=config)
        messagebox.showinfo("Success", f"PDF created successfully:\n{pdf_path}")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred:\n{e}")

if __name__ == "__main__":
    main()