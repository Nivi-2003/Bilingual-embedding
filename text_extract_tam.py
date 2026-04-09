import fitz
import pytesseract
from PIL import Image
import io
import re


pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"



DATE_TIME_PATTERN = re.compile(
    r"\b\d{2}[\/\.-]\d{2}[\/\.-]\d{4}\s*\d{2}:\d{2}:\d{2}\b"
)

DATE_ONLY_PATTERN = re.compile(
    r"\b\d{2}[\/\.-]\d{2}[\/\.-]\d{4}\b"
)


def clean_ocr_text(text):

    cleaned_lines = []

    for line in text.split("\n"):

        line = line.strip()

    
        if DATE_TIME_PATTERN.search(line):
            continue

        
        if DATE_ONLY_PATTERN.fullmatch(line):
            continue

        cleaned_lines.append(line)

    return "\n".join(cleaned_lines)


def extract_tamil_pdf(input_pdf, output_txt):

    doc = fitz.open(input_pdf)
    full_text = ""

    for page in doc:

        pix = page.get_pixmap(dpi=300)
        img = Image.open(io.BytesIO(pix.tobytes()))

        text = pytesseract.image_to_string(img, lang="tam")

        
        text = clean_ocr_text(text)

        full_text += text + "\n"

    with open(output_txt, "w", encoding="utf-8") as f:
        f.write(full_text)

    print("Tamil OCR text extracted ")


extract_tamil_pdf("Tamil_book.pdf", "tamil_output.txt")
