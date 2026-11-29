import math

import pytest

from unit_conversion import unit_converter


def test_unit_conversion_successful():
    """
    Check the unit_conversion successfully converts and returns converted output
    """

    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3,
            },
        }
    }

    result = unit_converter(
        value=1,
        unit_category="distance",
        source_unit="kilometres",
        target_unit="metres",
        data=data,
    )

    assert math.isclose(result, 1000)


def test_using_non_base_units():
    """
    Check the function successfully converts using non-base units
    """
    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3,
                "centimetres": 1e-2
            },
        }
    }

    result = unit_converter(
        value=1,
        unit_category="distance",
        source_unit="kilometres",
        target_unit="centimetres",
        data=data,
    )

    assert math.isclose(result, 1e5)


def test_decimal_value():
    """
    Check the function successfully converts a decimal value
    """
    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3
            },
        }
    }

    result = unit_converter(
        value=1.5,
        unit_category="distance",
        source_unit="kilometres",
        target_unit="metres",
        data=data,
    )

    assert math.isclose(result, 1500)


def test_decimal_string_value():
    """
    Check the function successfully converts a decimal string value
    """
    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3,
            },
        }
    }

    result = unit_converter(
        value="1.5",
        unit_category="distance",
        source_unit="kilometres",
        target_unit="metres",
        data=data,
    )

    assert math.isclose(result, 1500)


def test_zero_returns_zero():
    """
    Check that value of 0 returns 0
    """
    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3,
            },
        }
    }

    result = unit_converter(
        value=0,
        unit_category="distance",
        source_unit="metres",
        target_unit="kilometres",
        data=data,
    )

    assert result == 0


def test_string_numeric_returns_numeric():
    """
    Check that string numeric returns a numeric
    """
    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3,
            },
        }
    }

    result = unit_converter(
        value="4",
        unit_category="distance",
        source_unit="metres",
        target_unit="kilometres",
        data=data,
    )

    assert math.isclose(result, 0.004)


def test_empty_string():
    """
    Check for empty string value
    """
    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3,
            },
        }
    }

    invalid_empty_string_value = ""

    with pytest.raises(ValueError, match="Value must be numeric"):
        unit_converter(
            value=invalid_empty_string_value,
            unit_category="distance",
            source_unit="kilometres",
            target_unit="metres",
            data=data,
        )


def test_scientific_notation_string_returns_numeric():
    """
    Check that a scientific notation string returns an output
    """
    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3,
            },
        }
    }

    result = unit_converter(
        value="5e3",
        unit_category="distance",
        source_unit="metres",
        target_unit="kilometres",
        data=data,
    )

    assert math.isclose(result, 5)


def test_invalid_category():
    """
    Check for an unknown unit category with a ValueError
    """
    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3,
            },
        }
    }

    invalid_category_unit = "invalid_category"

    with pytest.raises(ValueError, match=f"Unknown category: '{invalid_category_unit}"):
        unit_converter(
            value=1,
            unit_category=invalid_category_unit,
            source_unit="kilometres",
            target_unit="metres",
            data=data,
        )


def test_invalid_source_unit():
    """
    Check for an unknown source unit with a ValueError
    """
    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3,
            },
        }
    }

    invalid_source_unit = "invalid_source_unit"

    with pytest.raises(
        ValueError, match=f"Unknown source unit: '{invalid_source_unit}'"
    ):
        unit_converter(
            value=1,
            unit_category="distance",
            source_unit=invalid_source_unit,
            target_unit="metres",
            data=data,
        )


def test_invalid_target_unit():
    """
    Check for an unknown target unit with a ValueError
    """
    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3,
            },
        }
    }

    invalid_target_unit = "invalid_target_unit"

    with pytest.raises(
        ValueError, match=f"Unknown target unit: '{invalid_target_unit}'"
    ):
        unit_converter(
            value=1,
            unit_category="distance",
            source_unit="kilometres",
            target_unit=invalid_target_unit,
            data=data,
        )


def test_value_invalid():
    """
    Check for non-numeric value string
    """
    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3,
            },
        }
    }

    invalid_string_value = "value_is_string"

    with pytest.raises(ValueError, match=f"Given value is: '{invalid_string_value}'"):
        unit_converter(
            value=invalid_string_value,
            unit_category="distance",
            source_unit="kilometres",
            target_unit="metres",
            data=data,
        )


def test_negative_value():
    """
    Check for negative value
    """
    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3,
            },
        }
    }

    negative_value = -1

    with pytest.raises(ValueError, match="Value cannot be a negative value"):
        unit_converter(
            value=negative_value,
            unit_category="distance",
            source_unit="kilometres",
            target_unit="metres",
            data=data,
        )


def test_negative_decimal_string_value():
    """
    Check for negative string value
    """
    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3,
            },
        }
    }

    negative_value = "-1.5"

    with pytest.raises(ValueError, match="Value cannot be a negative value"):
        unit_converter(
            value=negative_value,
            unit_category="distance",
            source_unit="kilometres",
            target_unit="metres",
            data=data,
        )


def test_unit_converting_itself():
    """
    Check the unit_conversion successfully converts and returns converted output
    """
    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3,
            },
        }
    }
    result = unit_converter(
        value=1,
        unit_category="distance",
        source_unit="metres",
        target_unit="metres",
        data=data,
    )

    assert math.isclose(result, 1)


def test_not_a_number_value():
    """
    Check the value is not a number (nan)
    """
    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3,
            },
        }
    }

    not_a_number = "nan"

    with pytest.raises(ValueError, match="Value must be a finite number"):
        unit_converter(
            value=not_a_number,
            unit_category="distance",
            source_unit="kilometres",
            target_unit="metres",
            data=data,
        )


def test_inf_value():
    """
    Check the value is inf
    """
    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3,
            },
        }
    }

    inf_number = "inf"

    with pytest.raises(ValueError, match="Value must be a finite number"):
        unit_converter(
            value=inf_number,
            unit_category="distance",
            source_unit="kilometres",
            target_unit="metres",
            data=data,
        )


def test_negative_inf_value():
    """
    Check the value is negative inf
    """
    data = {
        "distance": {
            "base_unit": "metres",
            "units": {
                "metres": 1,
                "kilometres": 1e3,
            },
        }
    }

    inf_number = "-inf"

    with pytest.raises(ValueError, match="Value must be a finite number"):
        unit_converter(
            value=inf_number,
            unit_category="distance",
            source_unit="kilometres",
            target_unit="metres",
            data=data,
        )
