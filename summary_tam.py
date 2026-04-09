import json
from google import genai
import time
import sys
import io


sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


API_KEY = input("\nEnter your Google Gemini API key: ").strip()
if not API_KEY:
    print("\nX No API key provided!")
    print("\nGet free API key from: https://makersuite.google.com/app/apikey")
    exit(1)

client = genai.Client(api_key=API_KEY)
print("\n> API configured successfully!\n")


with open("tamil_chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

print(f"Processing {len(chunks)} paragraphs...\n")


for i, chunk in enumerate(chunks, 1):
    text = chunk["paragraph"]
    
    prompt = f"""Read this Tamil text carefully and provide a SHORT summary in Tamil (2-3 sentences) that captures the main idea in simple words:

{text}

Summary in Tamil:"""
    
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        summary = response.text.strip()
        chunk["summary"] = summary
        print(f"[OK] {i}/{len(chunks)} - Generated summary")
        time.sleep(1)  
        
    except Exception as e:
        print(f"[ERROR] {i}/{len(chunks)} - {str(e)}")
        chunk["summary"] = "Summary generation failed"


with open("tamil_chunks_with_summaries.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, ensure_ascii=False, indent=2)

print("Process completed")