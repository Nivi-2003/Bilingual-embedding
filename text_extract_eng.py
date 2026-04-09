import pymupdf
import re


def clean_unit(input_pdf, output_pdf):

    doc = pymupdf.open(input_pdf)
    new_doc = pymupdf.open()

    REMOVE_WORDS = [
        "LEARNING OBJECTIVES",
        "PROBLEM",
        "ACTIVITY",
        "DO YOU KNOW",
        "POINTS TO REMEMBER",
        "EVALUATION"
    ]

    clean_lines = []
    deleting = False

    for page in doc:

        page_width = page.rect.width
        middle_x = page_width / 2

        blocks = page.get_text("blocks")

        left_blocks = []
        right_blocks = []

       
        for b in blocks:
            x0, y0, x1, y1, text, *_ = b

            if x0 < middle_x:
                left_blocks.append((y0, text))
            else:
                right_blocks.append((y0, text))

        
        left_blocks.sort(key=lambda x: x[0])
        right_blocks.sort(key=lambda x: x[0])

        ordered_blocks = left_blocks + right_blocks

       
        for _, block_text in ordered_blocks:

            lines = block_text.split("\n")

            for line in lines:

                line = line.strip()
                upper = line.upper()

                if not line:
                    continue

              
                if "VII STD SCIENCE" in upper:
                    continue
                if re.fullmatch(r"\d+", line):
                    continue

                
                if any(word in upper for word in REMOVE_WORDS):
                    deleting = True
                    continue

               
                if re.match(r"^\d+(\.\d+)*\s", line):
                    deleting = False

                if deleting:
                    continue

               
                line = re.sub(r"\s{2,}", " – ", line)

                clean_lines.append(line)

    doc.close()

    
    page = new_doc.new_page()
    y = 50

    for line in clean_lines:

        if y > 780:
            page = new_doc.new_page()
            y = 50

        
        if re.match(r"^\d+(\.\d+)*", line):
            page.insert_text((50, y), line, fontsize=13)
            y += 22
        else:
            page.insert_text((50, y), line, fontsize=11)
            y += 16

    new_doc.save(output_pdf)
    new_doc.close()

    print("Process completed")


clean_unit("English_book.pdf", "Unit1_Clean_Output.pdf")
