"""Cleans messy_sales.csv and writes clean_report.xlsx."""
import pandas as pd

raw = pd.read_csv("messy_sales.csv", dtype=str)
df = raw.drop_duplicates().copy()

df["City"] = df["City"].str.strip().str.title()
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%d-%m-%Y")
price = df["Unit Price"].str.replace("Rs", "").str.replace(",", "").str.strip()
df["Unit Price"] = price.astype(int)
df["Quantity"] = pd.to_numeric(df["Quantity"])

# Never guess a missing quantity: set those rows aside for the client to check
review = df[df["Quantity"].isna()]
clean = df.dropna(subset=["Quantity"]).copy()
clean["Amount"] = clean["Quantity"] * clean["Unit Price"]

by_city = clean.groupby("City", as_index=False)["Amount"].sum()
by_product = clean.groupby("Product", as_index=False)["Amount"].sum()
summary = pd.DataFrame({
    "Check": ["Rows received", "Duplicates removed", "Rows needing review", "Clean rows"],
    "Count": [len(raw), len(raw) - len(df), len(review), len(clean)],
})

with pd.ExcelWriter("clean_report.xlsx", engine="openpyxl") as writer:
    for name, table in [("Summary", summary), ("Clean Data", clean), ("Needs Review", review),
                        ("By City", by_city), ("By Product", by_product)]:
        table.to_excel(writer, sheet_name=name, index=False)
        sheet = writer.sheets[name]
        for column in sheet.columns:
            sheet.column_dimensions[column[0].column_letter].width = 22
            for cell in column[1:]:
                if cell.is_date:
                    cell.number_format = "dd-mm-yyyy"
print(summary.to_string(index=False))
