from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

files = [
    "python",
    "java",
    "dbms",
    "ml",
    "cloudcomputing",
    "ai"
]

for file in files:
    c = canvas.Canvas(f"{file}.pdf", pagesize=letter)
    
    with open(f"docs/{file}.txt", "r", encoding="utf-8") as f:
        text = f.read()

    c.drawString(50, 750, text[:3000])  # basic simple PDF
    c.save()

print("PDFs created!")