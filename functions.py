# Create a function to convert a value to a different unit of measurement
def distance_conversion(source_unit: str,
                        target_unit: str,
                        value: float
                        ):
    """
    This function takes an input - miles, and returns an output - kilometres
    
    Args:
        source_unit:  a unit of measurement - for instance km, miles, cm
        target_unit: the desired conversion unit
        value:  the value to be converted


    Returns:
    output: the converted value
    unit: the unit of measurement for the output

    Raises:
    
    """
    if value == 0:
        raise ValueError("You have provided an invalid value to convert, please use a valid number")

    if value <0:
        raise ValueError("You have entered a negative value to convert, please use a positive number")


    if (source_unit == "km" and target_unit == "miles"):
        output = value / 1.60934
   

    return(output)

distance_conversion(source_unit="km",target_unit="miles",value=-1)
