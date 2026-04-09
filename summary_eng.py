import json
from transformers import T5ForConditionalGeneration, T5Tokenizer

print("Loading")
model = T5ForConditionalGeneration.from_pretrained("t5-base")
tokenizer = T5Tokenizer.from_pretrained("t5-base")

with open("unit1_chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

print(f"Generating summaries for {len(chunks)} chunks\n")

for i, chunk in enumerate(chunks, 1):
    print(f"[{i}/{len(chunks)}] {chunk['id']}")
    
    paragraph = chunk["paragraph"]
    
    if len(paragraph.split()) < 10:
        chunk["summary"] = paragraph
        continue
    
    
    input_text = f"summarize: {paragraph}"
    inputs = tokenizer(input_text, max_length=512, truncation=True, return_tensors="pt")
    
    summary_ids = model.generate(
        inputs["input_ids"],
        max_length=60,
        min_length=20,
        length_penalty=2.0,
        num_beams=4,
        early_stopping=True
    )
    
    summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
    chunk["summary"] = summary
    print(f"  {summary}\n")

with open("unit1_chunks_with_summary.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, indent=2, ensure_ascii=False)

print("Done! Saved to: unit1_chunks_with_summary.json")
