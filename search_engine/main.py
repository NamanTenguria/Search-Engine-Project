# main.py

from indexer import index_pdf

def main():
    num_pdfs = int(input("Enter the number of PDF files: "))
    pdf_paths = []
    for i in range(num_pdfs):
        pdf_path = input(f"Enter the path of PDF file {i+1}: ")
        pdf_paths.append(pdf_path)

    for pdf_path in pdf_paths:
        print(f"Indexing text from {pdf_path}...")
        index_pdf(pdf_path)
        print()

if __name__ == "__main__":
    main()
