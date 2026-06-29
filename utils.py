"""Helper functions for logging and console feedback."""
import sys

def log_info(message):
    print(f"[INFO] {message}")

def log_error(message):
    print(f"[ERROR] {message}", file=sys.stderr)

def log_success(message):
    print(f"[SUCCESS] {message}")