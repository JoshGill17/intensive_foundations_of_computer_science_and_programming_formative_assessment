# TODO - Create a test for missing file path
# TODO - Create a test for an invalid JSON file

import json

from conversion_rates_loader import load_conversion_rates


# Test to check the conversion_rates_loader correctly parses a valid JSON file and returns a dictionary
def test_returns_dictionary_from_valid_json_file(tmp_path):
    """
    Test to check the conversion_rates_loader correctly parses a valid JSON file,
    and returns a dictionary
    """
    expected_json = {"time": {"base_unit": "seconds", "units": {"minutes": 60, "hours": 3600}}}
    test_json_file = tmp_path / "valid_conversion_rates.json"
    test_json_file.write_text(json.dumps(expected_json),
        encoding="utf-8",
    )

    result = load_conversion_rates(test_json_file)

    assert result == expected_json
    
