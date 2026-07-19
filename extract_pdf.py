import pypdf

def extract_text_from_pdf(pdf_path, output_txt_path):
    try:
        reader = pypdf.PdfReader(pdf_path)
        print(f"Total pages: {len(reader.pages)}")
        full_text = []
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            full_text.append(f"--- PAGE {i+1} ---")
            full_text.append(text)
        with open(output_txt_path, 'w', encoding='utf-8') as f:
            f.write("\n".join(full_text))
        print("Text successfully extracted and saved.")
    except Exception as e:
        print(f"Error extracting PDF text: {e}")

extract_text_from_pdf("c:/Users/Nikhil/Downloads/Steel Construction Research Plan.pdf", "c:/Users/Nikhil/Desktop/PPT/steel_research.txt")
