import pandas as pd
import pdfplumber

print("=== CSV: Pacific One card ===")
df = pd.read_csv("data/pacific_one_card_2026-03_04.csv")
print(df.head(10))
print(df.dtypes)

print("=== PDF: First Meridian ===")
with pdfplumber.open("data/first_meridian_statement_2026-03.pdf") as pdf:
    print(pdf.pages[0].extract_text()[:1500])

print("=== PDF: Cascade CU ===")
with pdfplumber.open("data/cascade_cu_statement_2026-04.pdf") as pdf:
    print(pdf.pages[0].extract_text()[:1500])