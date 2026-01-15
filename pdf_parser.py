import pdfplumber
import pandas as pd

def extract_tables_from_pdf(pdf_path):
    all_rows = []

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            # extract_table returns a list of lists, or None if no table found
            table = page.extract_table()
            if table:
                for row in table:
                    # Filter out None and empty strings to remove "ghost" columns
                    cleaned_row = [cell for cell in row if cell and str(cell).strip()]
                    
                    # Basic filtering to keep relevant rows
                    if cleaned_row and any("BSSE" in str(cell) for cell in cleaned_row):
                        all_rows.append(cleaned_row)

    if not all_rows:
        return pd.DataFrame()

    # Determine max columns to ensure shape consistency (though extract_table usually handles this)
    max_cols = max(len(r) for r in all_rows)
    # Pad rows just in case
    all_rows = [r + [""] * (max_cols - len(r)) for r in all_rows]

    # Create DataFrame
    df = pd.DataFrame(all_rows)
    
    # Rename columns if we have enough
    expected_cols = ['DAY', 'DATE', 'TIME', 'COURSE', 'UNIT CODE', 'UNIT NAME', 'CLASS SIZE', 'LECTURER', 'ROOM']
    
    # Fix Friday row data specifically for BNCS 2103
    fixed_rows = []
    for row in all_rows:
        # Check if it's the problematic Friday row (BNCS 2103)
        if "BNCS 2103" in str(row):
            # It seems to be missing Unit Name and Room based on debug output:
            # ['FRIDAY', '16.01.2026', '11:30AM-1:30PM', 'BSSE Y2 S1', 'BNCS 2103', '63', 'Doreen Mango']
            # We want: Day, Date, Time, Course, Unit Code, Unit Name, Class Size, Lecturer, Room
            # Current: 0,   1,    2,    3,      4,         5(Size), 6(Lecturer)
            # Need to insert Unit Name at 5, and Room at 8
            
            # Create a new list to avoid modifying original
            new_row = list(row)
            
            # The row is likely padded to max_cols (e.g. 9) already.
            # Original: [Day, Date, Time, Course, Code, Size, Lecturer, '', '']
            # We want:  [Day, Date, Time, Course, Code, Name, Size, Lecturer, Room]
            
            # Insert Unit Name at index 5
            # This shifts Size to 6, Lecturer to 7, '' to 8, '' to 9
            new_row.insert(5, "CLOUD COMPUTING AND VIRTUALIZATION")
            
            # Now set Room at index 8. 
            # If the row was padded, index 8 is likely empty string now (shifted from 7).
            # We'll set it to "TBA" as requested ("check for the room").
            if len(new_row) > 8:
                new_row[8] = "TBA"
            
            # Ensure we stick to expected columns length (9)
            new_row = new_row[:9]
            
            fixed_rows.append(new_row)
        else:
            fixed_rows.append(row)
            
    df = pd.DataFrame(fixed_rows)

    if df.shape[1] >= len(expected_cols):
        df.columns = expected_cols + [f"Col_{i}" for i in range(len(expected_cols), df.shape[1])]
    else:
        # If fewer columns than expected, just name the ones we have
        df.columns = expected_cols[:df.shape[1]]

    return df
