from pathlib import Path
import shutil

def create_batches(input_dir: Path, output_dir: Path, size=10):
    output_dir.mkdir(parents=True, exist_ok=True)
    pdfs = list(input_dir.glob("*.pdf"))
    batches = []

    for i in range(0, len(pdfs), size):
        batch_dir = output_dir / f"batch_{i//size+1:03}"
        batch_dir.mkdir(exist_ok=True)
        for pdf in pdfs[i:i+size]:
            shutil.copy(pdf, batch_dir)
        batches.append(batch_dir)

    return batches
