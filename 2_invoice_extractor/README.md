# Excel Data Cleaning and Sales Report

## Problem
A sales file has duplicate orders, inconsistent city names, mixed price formats and missing quantities.

## Workflow
```mermaid
flowchart LR
    A[messy_sales.csv] --> B[Remove duplicates] --> C[Standardise city, date, price]
    C --> D{Quantity present?}
    D -- Yes --> E[Calculate amount and summaries]
    D -- No --> F[Needs Review sheet]
    E --> G[clean_report.xlsx]
    F --> G
```

## Results on the sample data
| Check | Count |
|---|---|
| Rows received | 215 |
| Duplicates removed | 15 |
| Rows needing review | 39 |
| Clean rows | 161 |

## Output
![Before and after](image_1_before_after.png)
![Summary](image_2_summary.png)

The report has five sheets: Summary, Clean Data, Needs Review, By City and By Product.

## Files
- `make_data.py`: creates the messy sample file
- `clean.py`: cleans it and writes the report

## Run
```bash
pip install pandas openpyxl
python make_data.py
python clean.py
```

## Limitations
Written for this column layout. Missing quantities are never guessed, so totals cover clean rows only.

*Self-initiated demo with made-up data.*
