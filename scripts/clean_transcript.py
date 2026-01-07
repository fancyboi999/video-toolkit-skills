#!/usr/bin/env python3
import sys
import re
import os

def clean_srt(content):
    # Remove SRT index numbers
    content = re.sub(r'^\d+\s*$', '', content, flags=re.MULTILINE)
    # Remove timestamps (e.g., 00:00:00,000 --> 00:00:00,000)
    content = re.sub(r'^\d{2}:\d{2}:\d{2},\d{3} --> \d{2}:\d{2}:\d{2},\d{3}.*$', '', content, flags=re.MULTILINE)
    # Remove HTML tags
    content = re.sub(r'<[^>]+>', '', content)
    # Remove extra empty lines
    lines = [line.strip() for line in content.split('\n') if line.strip()]
    # Deduplicate consecutive identical lines (often happens in auto-subs)
    result = []
    for line in lines:
        if not result or line != result[-1]:
            result.append(line)
    return '\n'.join(result)

def main():
    if len(sys.argv) < 2:
        print("Usage: clean_transcript.py <input_file.srt>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    if not os.path.exists(input_file):
        print(f"Error: File {input_file} not found.")
        sys.exit(1)
        
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    cleaned_content = clean_srt(content)
    
    output_file = os.path.splitext(input_file)[0] + ".txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(cleaned_content)
    
    print(f"Successfully cleaned transcript saved to: {output_file}")

if __name__ == "__main__":
    main()
