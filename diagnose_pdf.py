import pdfplumber
import sys

def diagnose(pdf_path):
    print(f"--- Diagnosing {pdf_path} ---")
    try:
        with pdfplumber.open(pdf_path) as pdf:
            if not pdf.pages:
                print("PDF has no pages.")
                return

            page = pdf.pages[0]
            
            print("\n[Raw Text Preview (First 500 chars)]")
            text = page.extract_text()
            print(text[:500] if text else "No text found.")

            print("\n[Table Extraction Preview]")
            tables = page.extract_table()
            if tables:
                for i, row in enumerate(tables[:5]):  # Show first 5 rows
                    print(f"Row {i}: {row}")
            else:
                print("No tables found using default settings.")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 diagnose_pdf.py <path_to_pdf>")
    else:
        diagnose(sys.argv[1])
