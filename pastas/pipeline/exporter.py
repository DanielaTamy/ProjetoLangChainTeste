import json
import pandas as pd
from pathlib import Path

def save_json(data: dict, output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)

    file_name = data.get("file_name", "unknown").replace(".pdf", "")
    file_path = output_dir / f"{file_name}.json"

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def generate_excel(all_results: list, output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(all_results)
    df.to_excel(output_dir / "resultado.xlsx", index=False)
