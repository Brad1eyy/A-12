import pandas as pd
from display import show_table
from rich.console import Console

from pdf_parser import extract_tables_from_pdf
from filters import filter_by_keyword

def reproduce():
    print("Extracting table from exam.pdf...")
    df = extract_tables_from_pdf("exam2.pdf")
    
    if df.empty:
        print("No data found in exam.pdf")
        return

    print(f"Extracted {len(df)} rows.")
    print("First 5 rows:")
    print(df.head().to_string())
    
    # Filter for BSSE Y2 S1
    print("Filtering for 'BSSE Y2 S1'...")
    df = filter_by_keyword(df, "BSSE Y2 S1")
    print(f"Rows after filtering: {len(df)}")

    print("Displaying table:")
    show_table(df)

if __name__ == "__main__":
    reproduce()
