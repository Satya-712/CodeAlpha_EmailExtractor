"""Entry point for CodeAlpha_EmailExtractor."""
import file_handler
import extractor
from utils import log_info, log_error, log_success

def main():
    input_path = "input.txt"
    lines = file_handler.read_file(input_path)
    
    if lines is None:
        return

    full_text = "".join(lines)
    unique_emails = extractor.extract_emails(full_text)

    # Display Statistics
    log_info(f"Total lines scanned: {len(lines)}")
    log_info(f"Unique email addresses found: {len(unique_emails)}")

    if not unique_emails:
        log_info("No valid email addresses were found in the file.")
    else:
        file_handler.write_results(unique_emails)
        log_success("Results saved to /output folder.")

if __name__ == "__main__":
    main()