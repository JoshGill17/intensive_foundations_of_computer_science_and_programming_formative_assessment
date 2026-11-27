# Import libraries
import json
from pathlib import Path

project_folder = Path(__file__).resolve().parent
conversion_file = project_folder / "data" / "conversion_rates.json"


# Create function to load in conversion rates JSON file
def load_conversion_rates(path: Path) -> dict:
    """
    Read a given JSON file at the path, parse the data and
    return as a Python dictionary.

    Args:
        path: the path of the JSON file to be read

    Returns:
        a dictionary of data values with a category name, a base unit and units with their conversion rate

    Raises:
        FileNotFoundError: If the file doesn't exist at the given path
        ValueError: If the file being parsed contains incorrect JSON
    """
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError as error:
        raise FileNotFoundError(
            f"The file cannot be found. Path was '{path}'. Check file exists at the path provided"
        ) from error
    except json.JSONDecodeError as error:
        raise ValueError(
            f"The JSON document being parsed could not be decoded. Path was '{path}'. Check the JSON syntax at line number {error.lineno} and column number {error.colno}"
        ) from error


# This code block only runs when the file is run directly, not when imported
if __name__ == "__main__":
    print(conversion_file)
    print(conversion_file.exists())
    print(load_conversion_rates(conversion_file))
