import pypdf

def extract_text(pdf_path, txt_path):
    try:
        reader = pypdf.PdfReader(pdf_path)
        print(f"Extracting {pdf_path}: {len(reader.pages)} pages")
        full_text = []
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            full_text.append(f"=== PAGE {i+1} ===")
            full_text.append(text)
        with open(txt_path, 'w', encoding='utf-8') as f:
            f.write("\n".join(full_text))
        print(f"Saved to {txt_path}")
    except Exception as e:
        print(f"Error for {pdf_path}: {e}")

# Extract both files
extract_text("C:/Users/Nikhil/Downloads/Types of steel.pdf", "C:/Users/Nikhil/Desktop/PPT/types_of_steel_extracted.txt")
extract_text("C:/Users/Nikhil/Downloads/Steel Construction Research Plan.pdf", "C:/Users/Nikhil/Desktop/PPT/research_plan_extracted.txt")
