# main.py
import argparse
from pdf_parser import extract_tables_from_pdf
from filters import filter_by_keyword
from display import show_table



def parse_args():
    parser = argparse.ArgumentParser(
        description="Exam Timetable PDF Analyzer"
    )
    parser.add_argument(
        "pdf",
        help="Path to exam timetable PDF"
    )
    parser.add_argument(
        "--course",
        help="Filter by course (e.g. BSSE 2.1)",
        required=False
    )

    return parser.parse_args()


def main():
    args = parse_args()

    df = extract_tables_from_pdf(args.pdf)

    if args.course:
        df = filter_by_keyword(df, args.course)

    show_table(df)



if __name__ == "__main__":
    main()
