"""Creates 12 made-up text-based PDF invoices (some with deliberate problems)."""
import os
import random
from reportlab.pdfgen import canvas

random.seed(3)
os.makedirs("invoices", exist_ok=True)
vendors = ["Demo Traders", "Sample Supplies", "Test Office Mart"]
for i in range(1, 13):
    subtotal = random.randint(20, 400) * 100
    tax = round(subtotal * 0.18)
    total = subtotal + tax + (500 if i == 5 else 0)   # invoice 5: wrong total
    number = "INV-1002" if i == 9 else f"INV-{1000+i}"  # invoice 9: repeated number
    lines = [f"Vendor: {random.choice(vendors)}", f"Invoice No: {number}",
             f"Date: {random.randint(1,28):02d}-11-2026", f"Subtotal: {subtotal}",
             f"Tax: {tax}", f"Total: {total}"]
    if i == 11:
        lines.pop(2)                                   # invoice 11: no date
    pdf = canvas.Canvas(f"invoices/invoice_{i:02d}.pdf")
    for row, text in enumerate(lines):
        pdf.drawString(72, 750 - row * 24, text)
    pdf.save()
