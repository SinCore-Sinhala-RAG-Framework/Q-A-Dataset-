import csv
import json

CSV_FILE = "input.csv"       # your input CSV file
JSON_FILE = "qa_data1.json"   # output JSON file

result = []

with open(CSV_FILE, "r", encoding="utf-8") as csvfile:
    reader = csv.reader(csvfile)

    for row in reader:
        if not row:
            continue
        
        text = row[0].strip()

        # Split by first '?'
        if "?" in text:
            question, answer = text.split("?", 1)
            question = question.strip() + "?"
            answer = answer.strip()
        else:
            # If no question mark found, skip
            continue

        # Add to JSON format
        result.append({
            "role": "user",
            "content": question
        })
        result.append({
            "role": "assistant",
            "content": answer
        })

# Write to JSON file
with open(JSON_FILE, "w", encoding="utf-8") as jsonfile:
    json.dump(result, jsonfile, ensure_ascii=False, indent=4)

print("✔ JSON file created successfully:", JSON_FILE)
