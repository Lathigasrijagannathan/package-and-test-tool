# Package and Test Tool

## Purpose
A Python command-line tool for validating synthetic invoice CSV records.

## Input files
- practice-data.csv
- data-dictionary.csv
- validation-template.csv

## Setup
Python 3 is required. No external packages are required.

## Run
From the project root:

python src/invoice_tool.py practice-data.csv --output output/validated-invoices.csv

## Run automated tests
python -m unittest discover -s tests -v

## Test cases
1. Normal input: validates 160 supplied synthetic records.
2. Empty input: reports that the input file is empty.
3. Duplicate input: reports duplicate invoice IDs.

## Assumptions and limitations
- Input CSV must contain invoice_id, quantity, unit_price and tax_rate columns.
- Numeric values must not be negative.
- This tool checks duplicate invoice IDs and basic numeric validity.
- Sample data is fictional practice data, not real customer data.
