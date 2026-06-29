"""Handles safe file reading and writing."""
import csv
import os
from utils import log_error

def read_file(filepath):
    """Reads content from a file; handles missing file error."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.readlines()
    except FileNotFoundError:
        log_error(f"File not found: {filepath}")
        return None

def write_results(emails, base_path="output"):
    """Saves results to both txt and csv formats."""
    if not os.path.exists(base_path):
        os.makedirs(base_path)

    # Save to TXT
    with open(f"{base_path}/emails.txt", 'w', encoding='utf-8') as f:
        f.write("\n".join(emails))

    # Save to CSV
    with open(f"{base_path}/emails.csv", 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["Email Address"])
        for email in emails:
            writer.writerow([email])