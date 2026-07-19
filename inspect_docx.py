import zipfile
import xml.etree.ElementTree as ET

def get_docx_text(path):
    try:
        with zipfile.ZipFile(path) as z:
            xml_content = z.read('word/document.xml')
            root = ET.fromstring(xml_content)
            paragraphs = []
            for elem in root.iter():
                if elem.tag.endswith('t') and elem.text:
                    paragraphs.append(elem.text)
            return "".join(paragraphs)
    except Exception as e:
        return str(e)

print("--- INTRODUCTION.DOCX ---")
print(get_docx_text("c:/Users/Nikhil/Desktop/introduction.docx")[:1000])

print("\n--- DS LITERATURE REVIEW.DOCX ---")
print(get_docx_text("c:/Users/Nikhil/Desktop/Archi/Word Files/ds literature review.docx")[:1000])
