# Import libraries
import json
from pathlib import Path

project_folder = Path(__file__).resolve().parent
conversion_file = project_folder / "data" / "conversion_rates.json"

def load_conversion_rates(path):
    with open(path, encoding="utf-8") as file:
        return json.load(file)

# This code block only runs when the file is run directly, not when imported
if __name__ == "__main__":
    print(conversion_file)
    print(conversion_file.exists())

print(load_conversion_rates(conversion_file))