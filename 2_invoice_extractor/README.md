# PDF Invoice to Excel Extractor with Validation

## Problem
Typing invoice details by hand is slow, and errors are easy to miss.

## Workflow
```mermaid
flowchart LR
    A[PDF invoices] --> B[Read text] --> C[Find fields] --> D{Checks pass?}
    D -- Yes --> E[Status: OK]
    D -- No --> F[Status: reason]
    E --> G[invoice_register.xlsx]
    F --> G
```

## Checks
- Missing field
- Subtotal plus tax does not equal total
- Repeated invoice number

## Results on the sample data
12 invoices: 8 OK, 2 sharing a repeated number, 1 wrong total, 1 missing date.

## Output
![Invoice register](image_1_register.png)

## Files
- `make_invoices.py`: creates the sample PDFs
- `extract.py`: reads and checks them, then writes the register
- `invoices/`: sample input

## Run
```bash
pip install pandas openpyxl pdfplumber reportlab
python make_invoices.py
python extract.py
```

## Limitations
Works on text-based PDFs with this layout. Scanned invoices or other layouts need extra work.

*Self-initiated demo with made-up data.*
