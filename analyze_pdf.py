import fitz
import sys

sys.stdout.reconfigure(encoding='utf-8')

doc = fitz.open(r"C:\Users\sanmu\Downloads\Java_Mini_Project_Report.pdf")

for i, page in enumerate(doc):
    print(f"=== PAGE {i+1} ===")
    blocks = page.get_text("dict")["blocks"]
    for b in blocks:
        if b.get("type") == 0:
            for line in b["lines"]:
                line_str = ""
                font_str = ""
                for span in line["spans"]:
                    line_str += span["text"] + " "
                    font_str = f"{span['font']}, {round(span['size'], 1)}pt"
                bbox = [round(x, 1) for x in line["bbox"]]
                print(f"  [{bbox[0]},{bbox[1]}] ({font_str}): {line_str.strip()[:90]}")
        elif b.get("type") == 1:
            bbox = [round(x, 1) for x in b["bbox"]]
            print(f"  IMAGE BLOCK bbox={bbox}")
