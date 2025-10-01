import PyPDF2
import sys

def print_pdf_metadata(pdf_path):
    with open(pdf_path, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        metadata = reader.metadata
        for key, value in metadata.items():
            print(f"{key}: {value}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python script.py <pdf_file>")
        sys.exit(1)
    # Join all arguments after the script name to support spaces in filename
    pdf_file = " ".join(sys.argv[1:])
    print_pdf_metadata(pdf_file)

