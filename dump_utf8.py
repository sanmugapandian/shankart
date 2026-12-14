import fitz

doc = fitz.open(r"C:\Users\sanmu\Downloads\Java_Mini_Project_Report.pdf")
with open("pdf_structure_utf8.txt", "w", encoding="utf-8") as f:
    for i, page in enumerate(doc):
        f.write(f"=== PAGE {i+1} ===\n")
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
                    f.write(f"  [{bbox[0]},{bbox[1]}] ({font_str}): {line_str.strip()}\n")
            elif b.get("type") == 1:
                bbox = [round(x, 1) for x in b["bbox"]]
                f.write(f"  IMAGE BLOCK bbox={bbox}\n")
print("Done!")
