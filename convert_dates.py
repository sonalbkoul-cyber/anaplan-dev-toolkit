import csv
import sys
from datetime import datetime

def convert_date(value, from_fmt, to_fmt):
    try:
        return datetime.strptime(value.strip(), from_fmt).strftime(to_fmt)
    except ValueError:
        return value

def convert_csv(input_file, output_file, col_name, from_fmt, to_fmt):
    with open(input_file, "r", newline="", encoding="utf-8-sig") as infile:
        reader = csv.DictReader(infile)
        fieldnames = reader.fieldnames

        if col_name not in fieldnames:
            print(f"Error: column '{col_name}' not found in CSV.")
            print(f"Available columns: {', '.join(fieldnames)}")
            sys.exit(1)

        rows = []
        converted = 0
        skipped = 0
        for row in reader:
            original = row[col_name]
            row[col_name] = convert_date(original, from_fmt, to_fmt)
            if row[col_name] != original:
                converted += 1
            else:
                skipped += 1
            rows.append(row)

    with open(output_file, "w", newline="", encoding="utf-8") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nDone.")
    print(f"  Column    : {col_name}")
    print(f"  From      : {from_fmt}")
    print(f"  To        : {to_fmt}")
    print(f"  Converted : {converted} rows")
    print(f"  Unchanged : {skipped} rows (format didn't match — left as-is)")
    print(f"  Output    : {output_file}")

def print_help():
    print("""
Date Format Converter for Anaplan CSV imports
─────────────────────────────────────────────
Usage:
  python convert_dates.py <input.csv> <output.csv> <column> <from_format> <to_format>

Arguments:
  input.csv     Source CSV file
  output.csv    Output CSV file (original is never modified)
  column        Column name containing dates to convert
  from_format   Current date format (Python strftime codes)
  to_format     Target date format (Python strftime codes)

Common format codes:
  %b   Abbreviated month name     Jan, Feb, Mar
  %B   Full month name            January, February
  %m   Month as zero-padded number  01, 02, 12
  %y   2-digit year               24, 25
  %Y   4-digit year               2024, 2025
  %d   Day as zero-padded number  01, 15, 31

Examples:
  Jan-24   →  Jan 2024   : "%b-%y"  →  "%b %Y"
  Jan-24   →  01/2024    : "%b-%y"  →  "%m/%Y"
  Jan-24   →  2024-01    : "%b-%y"  →  "%Y-%m"
  01/2024  →  Jan 2024   : "%m/%Y"  →  "%b %Y"
  01/01/2024 → 2024-01-01: "%d/%m/%Y" → "%Y-%m-%d"
""")

if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] in ("--help", "-h", "help"):
        print_help()
        sys.exit(0)

    if len(sys.argv) != 6:
        print("Usage: python convert_dates.py <input.csv> <output.csv> <column> <from_format> <to_format>")
        print("       python convert_dates.py --help   for format code reference")
        sys.exit(1)

    _, input_file, output_file, col_name, from_fmt, to_fmt = sys.argv
    convert_csv(input_file, output_file, col_name, from_fmt, to_fmt)
