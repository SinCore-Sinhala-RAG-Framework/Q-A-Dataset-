# Q&A Data Conversion Tool

A Python utility to convert Q&A data from CSV format to JSON format, suitable for training conversational AI models or building Q&A datasets.

## Overview

This project reads question-answer pairs from a CSV file, parses them, and converts them into a structured JSON format with user and assistant roles. This format is commonly used for fine-tuning language models and building chatbot training datasets.

## Features

- **CSV to JSON Conversion**: Automatically converts Q&A pairs from CSV to JSON format
- **Automatic Q&A Splitting**: Intelligently splits text on the first `?` character to separate questions from answers
- **UTF-8 Support**: Handles multilingual content including non-ASCII characters
- **Structured Output**: Generates properly formatted JSON with user/assistant role pairs

## Project Structure

```
Q&A/
├── main.py              # Main conversion script
├── input.csv            # Input CSV file with Q&A data
├── qa_data.json         # Output JSON file (generated)
├── qa_data1.json        # Alternative output JSON file (generated)
└── data raw file/       # Raw data storage directory
    └── input.csv        # Backup input file
```

## Installation

No external dependencies required beyond Python's standard library.

**Requirements:**
- Python 3.6+

## Usage

1. Prepare your input CSV file with one Q&A pair per row in the format:
   ```
   "Question text? Answer text"
   ```

2. Update the CSV_FILE variable in `main.py` if using a different input filename:
   ```python
   CSV_FILE = "your_input_file.csv"
   JSON_FILE = "your_output_file.json"
   ```

3. Run the script:
   ```bash
   python main.py
   ```

4. The script will generate a JSON file with the converted Q&A data.

## Input Format

The input CSV should contain Q&A pairs in the following format:

```csv
"Question here? Answer here"
"Another question? Another answer"
```

**Important:** Questions and answers must be separated by a `?` character.

## Output Format

The generated JSON file contains an array of alternating user and assistant messages:

```json
[
    {
        "role": "user",
        "content": "Question here?"
    },
    {
        "role": "assistant",
        "content": "Answer here"
    },
    {
        "role": "user",
        "content": "Another question?"
    },
    {
        "role": "assistant",
        "content": "Another answer"
    }
]
```

## How It Works

1. **Read CSV**: Opens the input CSV file in UTF-8 encoding
2. **Parse Rows**: Iterates through each row in the CSV
3. **Split Q&A**: Splits each row on the first `?` character
4. **Clean Data**: Strips whitespace from questions and answers
5. **Format**: Converts to JSON with alternating user/assistant roles
6. **Write Output**: Saves the formatted JSON to the output file

## Error Handling

- **Empty Rows**: Automatically skips empty rows
- **Missing Question Mark**: Rows without a `?` character are skipped
- **Encoding**: Uses UTF-8 encoding to support multilingual content

## Example

**Input (input.csv):**
```
"What is Python? Python is a high-level programming language"
"How do you install Python? Visit python.org and follow the installation guide"
```

**Output (qa_data1.json):**
```json
[
    {
        "role": "user",
        "content": "What is Python?"
    },
    {
        "role": "assistant",
        "content": "Python is a high-level programming language"
    },
    {
        "role": "user",
        "content": "How do you install Python?"
    },
    {
        "role": "assistant",
        "content": "Visit python.org and follow the installation guide"
    }
]
```

## License

This project is provided as-is for data processing purposes.

## Notes

- Ensure your input CSV file uses proper UTF-8 encoding
- The script creates a new output file each time it runs, overwriting any existing file
- For large CSV files (>1GB), consider implementing batch processing
