import csv
import argparse
from pathlib import Path


def load_invoices(file_path):
    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def validate_invoices(rows):
    errors = []
    seen_ids = set()

    if not rows:
        errors.append("Input file is empty.")
        return errors

    for line_number, row in enumerate(rows, start=2):
        invoice_id = row.get("invoice_id", "").strip()

        if not invoice_id:
            errors.append(f"Row {line_number}: Missing invoice_id.")
        elif invoice_id in seen_ids:
            errors.append(f"Row {line_number}: Duplicate invoice_id {invoice_id}.")
        else:
            seen_ids.add(invoice_id)

        for field in ["quantity", "unit_price", "tax_rate"]:
            try:
                value = float(row.get(field, ""))
                if value < 0:
                    errors.append(f"Row {line_number}: {field} cannot be negative.")
            except (ValueError, TypeError):
                errors.append(f"Row {line_number}: Invalid {field}.")

    return errors


def main():
    parser = argparse.ArgumentParser(
        description="Validate synthetic invoice CSV records."
    )
    parser.add_argument("input", help="Path to input CSV file")
    parser.add_argument(
        "--output",
        default="output/validated-invoices.csv",
        help="Path to save valid invoice records"
    )
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.is_file():
        print(f"ERROR: Input file not found: {input_path}")
        return 1

    try:
        rows = load_invoices(input_path)
    except (OSError, csv.Error) as error:
        print(f"ERROR: Could not read CSV: {error}")
        return 1

    errors = validate_invoices(rows)

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print("-", error)
        return 1

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"VALIDATION PASSED: {len(rows)} records")
    print(f"Output saved to: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())