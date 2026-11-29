import math


def unit_converter(
    value: float | str,
    unit_category: str,
    source_unit: str,
    target_unit: str,
    data: dict,
) -> float:
    """
    Convert unit of measurement into another - time, distance, mass etc.

        Zero is accepted as a valid input, but negative values are not
        permitted. Numeric strings are converted to floating-point numbers
        before performing the unit conversion.

        Args:
            value: The value to be converted.
            unit_category: Category of unit of measurement to be converted
                - for instance distance, time, mass.
            source_unit: A unit of measurement - for instance kilometres,
                miles, centimetres.
            target_unit: The desired conversion unit.
            data: The data dictionary housing the conversions, consisting
                of a base_unit and units.

        Returns:
            conversion: The value expressed in the target unit.

        Raises:
            ValueError: If the value given is a non-numeric string.
            ValueError: If the value given is a negative value.
            ValueError: If the value given is not a finite number
            ValueError: If the unit_category does not exist within the
                data dictionary.
            ValueError: If the source_unit is not nested within the
                data[unit_category]["units"].
            ValueError: If the target_unit is not nested within the
                data[unit_category]["units"].
    """
    try:
        numeric_value = float(value)
    except ValueError:
        raise ValueError(f"Given value is: '{value}'. Value must be numeric")

    if not math.isfinite(numeric_value):
        raise ValueError(
            f"Given value is {numeric_value}. Value must be a finite number"
        )

    if numeric_value < 0:
        raise ValueError(
            f"Given value is {numeric_value}. Value cannot be a negative value"
        )

    if unit_category not in data:
        raise ValueError(
            f"Unknown category: '{unit_category}'. Valid categories: {list(data)}"
        )

    if source_unit not in data[unit_category]["units"]:
        raise ValueError(
            f"Unknown source unit: '{source_unit}'. Valid source units for {unit_category}: {list(data[unit_category]['units'])}"
        )

    if target_unit not in data[unit_category]["units"]:
        raise ValueError(
            f"Unknown target unit: '{target_unit}'. Valid target units for {unit_category}: {list(data[unit_category]['units'])}"
        )

    starting_factor = data[unit_category]["units"][source_unit]
    ending_factor = data[unit_category]["units"][target_unit]

    conversion = numeric_value * starting_factor / ending_factor
    return conversion
