# Remsha Ansari · Automation Portfolio

Python data cleaning, document extraction and RPA design.

## About me
- Associate Consultant, Technology & Automation, working in AI solution development
- B.Sc. Computer Science, Burhani College, Mumbai
- Core interests: Python, data analysis and automation

## Credentials
- Automation Anywhere University: Agentic Process Automation Developer Masterclass, Document Automation Masterclass
- Anthropic: Claude 101, Claude Code in Action (Aug 2026)

**Links:** [LinkedIn](https://www.linkedin.com/in/remsha-ansari/) · [GitHub](https://github.com/remsha-work) · [Portfolio](https://remsha-ansari.lovable.app/)

## Projects at a glance
| Project | What it shows | Tools |
|---|---|---|
| [1. Excel cleaning and sales report](1_excel_cleanup/) | Cleaning, review list, summaries | Python, pandas, openpyxl |
| [2. PDF invoice to Excel](2_invoice_extractor/) | Extraction and error checks | Python, pdfplumber, pandas |
| [3. A360 bot case study](3_bot_case_study/) | Hypothetical design and support guide | Automation Anywhere concepts |

---

## 1. Excel cleaning and sales report
**Problem:** duplicate orders, inconsistent city names, mixed price formats and missing quantities.

```mermaid
flowchart LR
    A[Messy CSV] --> B[Remove duplicates] --> C[Standardise values]
    C --> D{Quantity present?}
    D -- Yes --> E[Summaries by city and product]
    D -- No --> F[Needs Review sheet]
```

**Result on sample data:** 215 rows received, 15 duplicates removed, 39 set aside for review, 161 clean.

## 2. PDF invoice to Excel
**Problem:** typing invoice details by hand is slow and errors are easy to miss.

```mermaid
flowchart LR
    A[PDF invoices] --> B[Read text] --> C[Extract fields] --> D{Checks pass?}
    D -- Yes --> E[Marked OK]
    D -- No --> F[Marked with reason]
    E --> G[Excel register]
    F --> G
```

**Result on sample data:** 12 invoices: 8 OK, 2 sharing a repeated number, 1 wrong total, 1 missing date.

## 3. A360 bot case study: order to billing
*Hypothetical design. The company and figures are invented, and these bots have not been built.*

**Problem:** a fictional distributor types emailed orders into a billing system, checks them by eye and reports by hand.

### Solution
```mermaid
flowchart LR
    A[Order emails] --> B[Intake bot] --> C[Extraction bot] --> D{Validation}
    D -- Valid --> E[Entry bot] --> F[Reporting bot]
    D -- Failed --> G[Exception queue]
```

| Bot | Job | If something fails |
|---|---|---|
| Intake | Save and log attachments | Unsupported files go to a review folder |
| Extraction | Read order fields | Record marked as an exception |
| Entry | Post valid records | Retry once, then stop that record |
| Reporting | Email the daily summary | Flag count mismatches |

### Support flow
```mermaid
flowchart LR
    A[Bot fails] --> B[Read log and screenshot] --> C[Find cause]
    C --> D[Fix in test] --> E[User approval]
    E --> F[Release and watch] --> G[Record in issue log]
```

**Design rules:** never guess a missing value, never post an order twice, keep passwords in the Credential Vault.

**Testing covers:** valid, incomplete and duplicate orders, wrong totals, a closed billing system and a restart midway.

**Estimated impact (assumed, not measured):** staff time from 310 to 80 minutes a day.

---

## Note
These are self-initiated projects using made-up data, built with AI assistance. No employer or client data is included.
