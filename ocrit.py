from pathlib import Path
import re
import os

out = Path("out")  # This is actually the input

for root, dirs, files in out.walk():
    if not re.match(r"\d\d\d\d-\d\d", root.name):
        continue
    
    pdf = root / next(f for f in files if ".pdf" in f and "ocr" not in f)
    os.system(f"ocrmypdf \"{pdf}\" \"{"ocr "+pdf.name}\" --output-type pdf")
    
