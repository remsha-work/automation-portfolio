"""Reads every PDF in invoices/, checks it, and writes invoice_register.xlsx."""
import glob
import re
import pandas as pd
import pdfplumber

FIELDS = ["Vendor", "Invoice No", "Date", "Subtotal", "Tax", "Total"]

rows = []
for path in sorted(glob.glob("invoices/*.pdf")):
    with pdfplumber.open(path) as pdf:
        text = "\n".join(page.extract_text() or "" for page in pdf.pages)
    row = {"File": path.split("/")[-1].split("\\")[-1]}
    for field in FIELDS:
        match = re.search(rf"^{field}:\s*(.+)$", text, re.MULTILINE)
        row[field] = match.group(1).strip() if match else None
    rows.append(row)

df = pd.DataFrame(rows)
for field in ["Subtotal", "Tax", "Total"]:
    df[field] = pd.to_numeric(df[field])
repeated = df["Invoice No"].duplicated(keep=False)

def check(i, r):
    issues = []
    missing = [f for f in FIELDS if pd.isna(r[f])]
    if missing:
        issues.append("Missing " + ", ".join(missing))
    if r["Subtotal"] + r["Tax"] != r["Total"]:
        issues.append("Total does not match")
    if repeated[i]:
        issues.append("Repeated invoice number")
    return "; ".join(issues) or "OK"

df["Status"] = [check(i, r) for i, r in df.iterrows()]
with pd.ExcelWriter("invoice_register.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Register", index=False)
    for column in writer.sheets["Register"].columns:
        writer.sheets["Register"].column_dimensions[column[0].column_letter].width = 20
    writer.sheets["Register"].column_dimensions["H"].width = 40
print(df[["File", "Invoice No", "Total", "Status"]].to_string(index=False))
