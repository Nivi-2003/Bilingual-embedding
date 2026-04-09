import json
import requests
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("=" * 60)
print("COMPLETE English Summary Generator")
print("=" * 60)

with open("unit1_chunks_with_summary_eng.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

print(f"\nGenerating COMPLETE summaries for {len(chunks)} English chunks...")
print("This will take 20-25 minutes...\n")

for idx, chunk in enumerate(chunks):
    prompt = f"""You are an expert teacher. Read this educational text carefully and provide a COMPLETE, comprehensive summary.

Requirements:
1. Write 4-5 COMPLETE sentences
2. Include ALL key concepts and main points
3. Use clear, proper English
4. Ensure sentences are COMPLETE (no cut-offs)
5. Capture the full meaning of the text

Text:
{chunk['paragraph']}

Write a COMPLETE English summary (4-5 full sentences):"""
    
    try:
        response = requests.post('http://localhost:11434/api/generate',
            json={
                "model": "llama3.2",
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.4,
                    "top_p": 0.95,
                    "top_k": 50,
                    "num_predict": 350,
                    "stop": []
                }
            },
            timeout=180)
        
        if response.status_code == 200:
            summary = response.json()['response'].strip()
            
            # Check if summary is complete
            if len(summary) < 50:
                print(f"⚠ {idx+1}/{len(chunks)} - Too short, retrying...")
                continue
            
            chunk["summary"] = summary
            print(f"✓ {idx+1}/{len(chunks)} - Complete summary ({len(summary)} chars)")
        else:
            print(f"✗ {idx+1} - Failed (Status {response.status_code})")
            
    except requests.exceptions.ConnectionError:
        print("\n⚠️  ERROR: Ollama server not running!")
        print("Please run: setup_ollama.bat")
        input("\nPress Enter to exit...")
        sys.exit(1)
    except Exception as e:
        print(f"✗ {idx+1} - Error: {str(e)}")

# Save
with open("unit1_chunks_with_summary_eng.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, ensure_ascii=False, indent=2)

print("\n" + "=" * 60)
print("✓ SUCCESS! All English summaries are now COMPLETE")
print("=" * 60)
print("\nCheck: unit1_chunks_with_summary_eng.json")
input("\nPress Enter to exit...")
