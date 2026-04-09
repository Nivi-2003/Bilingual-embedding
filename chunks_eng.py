import pymupdf
import json
import re


def split_by_main_heading(input_pdf, output_json):

    doc = pymupdf.open(input_pdf)

    data = []
    buffer = ""
    chunk_id = 1

    
    main_heading_pattern = re.compile(r"^\d+\.\d+\s")

    for page in doc:

        text = page.get_text("text")
        lines = text.split("\n")

        for line in lines:

            line = line.strip()

            if not line:
                continue

            
            if main_heading_pattern.match(line):

                
                if buffer:
                    data.append({
                        "id": f"unit1_{chunk_id:03}",
                        "paragraph": buffer.strip()
                    })
                    chunk_id += 1
                    buffer = ""

                
                continue

            
            if re.match(r"^\d+\.\d+\.\d+", line):
                continue


            buffer += " " + line

    
    if buffer:
        data.append({
            "id": f"unit1_{chunk_id:03}",
            "paragraph": buffer.strip()
        })

    doc.close()

    with open(output_json, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print("JSON created!")


split_by_main_heading(
    "Clean_Output.pdf",
    "chunks_eng.json"
)
