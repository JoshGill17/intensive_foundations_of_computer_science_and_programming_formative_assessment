import json

import pytest

from conversion_rates_loader import load_conversion_rates


def test_returns_dictionary_from_valid_json_file(tmp_path):
    """
    Check the conversion_rates_loader correctly parses a valid JSON file,
    and returns a dictionary
    """
    expected_json = {
        "time": {
            "base_unit": "seconds",
            "units": {"minutes": 60, "hours": 3600},
        }
    }
    test_json_file = tmp_path / "valid_conversion_rates.json"
    test_json_file.write_text(
        json.dumps(expected_json),
        encoding="utf-8",
    )

    result = load_conversion_rates(test_json_file)

    assert result == expected_json


def test_raises_file_not_found_for_non_existent_file(tmp_path):
    """
    Check for a non-existent json file with a FileNotFoundError
    """

    test_json_file = tmp_path / "does_not_exist.json"

    with pytest.raises(FileNotFoundError, match="The file cannot be found"):
        load_conversion_rates(test_json_file)


def test_raises_for_invalid_json_file(tmp_path):
    """
    Check for an invalid .json file with a ValueError
    """
    test_json_file = tmp_path / "invalid_conversion_rates.json"

    test_json_file.write_text(
        """{
        "time": {
            "base_unit": "seconds",
            "units": {
                "minutes": 60,
                "hours": 3600
            },
        }
    }""",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="JSON syntax at line"):
        load_conversion_rates(test_json_file)
