import json
import re


def create_chunks(input_txt, output_json):

    with open(input_txt, "r", encoding="utf-8") as f:
        lines = f.readlines()

    
    main_heading = re.compile(r"^\d+\.\d+\s")

    sub_heading = re.compile(r"^\d+\.\d+\.\d+")

    chunks = []
    buffer = ""
    chunk_id = 1
    inside_section = False

    for line in lines:

        line = line.strip()

        if not line:
            continue


        if main_heading.match(line) and not sub_heading.match(line):

            if buffer:
                chunks.append({
                    "id": f"unit1_{chunk_id:03}",
                    "paragraph": buffer.strip()
                })
                chunk_id += 1
                buffer = ""

            inside_section = True
            continue   

       
        if inside_section:
            buffer += " " + line

    if buffer:
        chunks.append({
            "id": f"unit1_{chunk_id:03}",
            "paragraph": buffer.strip()
        })

   
    with open(output_json, "w", encoding="utf-8") as f:
        json.dump(chunks, f, indent=2, ensure_ascii=False)

    print("Chunking completed successfully")


create_chunks("tamil_output.txt", "tamil_chunks.json")
