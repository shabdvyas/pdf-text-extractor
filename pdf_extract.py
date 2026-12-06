"""PDF Text Extractor — by Shabd Vyas. Needs: pip install pypdf"""
import sys

def extract(path):
    try:
        from pypdf import PdfReader
    except ImportError:
        print("Install first: pip install pypdf"); return
    reader = PdfReader(path)
    for i, page in enumerate(reader.pages, 1):
        print(f"--- Page {i} ---")
        print(page.extract_text())

if __name__ == "__main__":
    extract(sys.argv[1] if len(sys.argv) > 1 else "document.pdf")
