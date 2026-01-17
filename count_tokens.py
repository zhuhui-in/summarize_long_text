#!/usr/bin/env python3
"""
Script to count total tokens in all txt files under a given directory.
Uses tiktoken for accurate token counting (OpenAI's tokenizer).
"""

import os
import glob
import sys
import tiktoken

def count_tokens(text, encoding_name="cl100k_base"):
    """Count tokens in text using tiktoken."""
    encoding = tiktoken.get_encoding(encoding_name)
    return len(encoding.encode(text))

def main():
    if len(sys.argv) != 2:
        print("Usage: python count_summary_tokens.py <directory>")
        sys.exit(1)

    target_dir = sys.argv[1]

    if not os.path.exists(target_dir):
        print("0")  # Return 0 if directory doesn't exist
        return

    # Get all txt files in target directory
    txt_files = glob.glob(os.path.join(target_dir, "*.txt"))

    if not txt_files:
        print("0")  # Return 0 if no txt files found
        return

    total_tokens = 0

    for file_path in txt_files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            token_count = count_tokens(content)
            total_tokens += token_count
        except Exception:
            continue  # Skip files that can't be read

    print(total_tokens)

if __name__ == "__main__":
    main()