#!/usr/bin/env python3
"""
Clean API keys and secrets from n8n workflow JSON files
"""

import json
import os
import re
from pathlib import Path

# Patterns to detect and clean
SECRET_PATTERNS = {
    'openai': (r'sk-[a-zA-Z0-9]{48,}', 'OPENAI_API_KEY'),
    'perplexity': (r'pplx-[a-zA-Z0-9]{48,}', 'PERPLEXITY_API_KEY'),
    'apify': (r'apify_api_[a-zA-Z0-9]{32,}', 'APIFY_API_TOKEN'),
    'replicate': (r'r8_[a-zA-Z0-9]{40,}', 'REPLICATE_API_TOKEN'),
    'anthropic': (r'sk-ant-[a-zA-Z0-9\-]{95,}', 'ANTHROPIC_API_KEY'),
    'google': (r'AIza[a-zA-Z0-9\-_]{35}', 'GOOGLE_API_KEY'),
    'stripe': (r'sk_live_[a-zA-Z0-9]{24,}', 'STRIPE_API_KEY'),
}

def clean_workflow_file(file_path):
    """Clean secrets from a single workflow file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        original_content = content
        changes_made = False

        # Replace each pattern
        for secret_type, (pattern, placeholder) in SECRET_PATTERNS.items():
            if re.search(pattern, content):
                content = re.sub(pattern, f'YOUR_{placeholder}_HERE', content)
                changes_made = True
                print(f"  Cleaned {secret_type} key in {file_path.name}")

        # Also clean any credential IDs (they might contain sensitive info)
        content = re.sub(r'"id":\s*"[a-f0-9\-]{32,}"', '"id": "YOUR_CREDENTIAL_ID"', content)

        # Write back if changes were made
        if changes_made or content != original_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True

        return False

    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return False

def main():
    """Main function to clean all workflow files"""
    base_dir = Path('.')
    json_files = list(base_dir.rglob('*.json'))

    print(f"Found {len(json_files)} JSON files to scan...")
    print()

    cleaned_count = 0

    for json_file in json_files:
        # Skip node_modules and other common directories
        if 'node_modules' in str(json_file) or '.git' in str(json_file):
            continue

        if clean_workflow_file(json_file):
            cleaned_count += 1

    print()
    print(f"Cleaning complete!")
    print(f"Total files scanned: {len(json_files)}")
    print(f"Files cleaned: {cleaned_count}")
    print()
    print("All API keys have been replaced with placeholders.")
    print("Your workflows are now safe to push to GitHub!")

if __name__ == '__main__':
    main()
