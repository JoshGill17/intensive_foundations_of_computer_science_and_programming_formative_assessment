import random
import math

from conversion_rates_loader import conversion_file, load_conversion_rates
from unit_conversion import unit_converter

data = load_conversion_rates(conversion_file)

name = input("What is your name? ")
print(f"Hello {name}, Welcome to the Conversion Rates quiz")


def quiz_input(input_value):
    """Verify the input is a valid number"""

    while True:
        entry = input(f"How many {input_value}? (or 'quit'): ").strip()

        if entry.lower() == "quit":
            return None

        try:
            return float(entry)
        except ValueError:
            print("Please enter a number.")


def quiz():
    right_answers = 0

    while True:
        value_to_convert = random.randint(1, 10)
        unit_category = random.choice(list(data))
        source_unit, target_unit = random.sample(list(data[unit_category]["units"]), 2)
        guess = input(
            f"What is {value_to_convert} {source_unit} in {target_unit} [Insert rest of text here], type 'quit' to stop the quiz: "
        ).strip()

        quiz_input(guess)

        if guess.lower() == "quit":
            break

        guess_float = float(guess)

        correct_answer = unit_converter(
            value=value_to_convert,
            unit_category=unit_category,
            source_unit=source_unit,
            target_unit=target_unit,
            data=data
        )

        if math.isclose(correct_answer,guess_float,rel_tol=4) == True:
    
            right_answers =+ 1

        else:
            break



quiz()
