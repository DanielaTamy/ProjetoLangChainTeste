from pathlib import Path
from pipeline.pdf_reader import extract_relevant_text
from pipeline.extractor import process_with_crew
from pipeline.exporter import save_json, generate_excel
from tqdm import tqdm

INPUT_DIR = Path("input_docs")
OUTPUT_DIR = Path("output")


def main():
    all_results = []

    pdfs = list(INPUT_DIR.glob("*.pdf"))

    for pdf in tqdm(pdfs, desc="Processando PDFs"):
        text = extract_relevant_text(pdf)
        result = process_with_crew(pdf.name, text)
        save_json(result, OUTPUT_DIR / "json")
        all_results.append(result)

    generate_excel(all_results, OUTPUT_DIR / "excel")


if __name__ == "__main__":
    main()
