import math
import random

from conversion_rates_loader import conversion_file, load_conversion_rates
from unit_conversion import unit_converter


def quiz_input(question):
    """Verify the input is a valid number."""

    while True:
        entry = input(question).strip()

        if entry.lower() == "quit":
            return None

        try:
            return float(entry)
        except ValueError:
            print("Please enter a number.")


def quiz(data, name):
    """Generate random conversion questions and track the score."""

    right_answers = 0

    while True:
        value_to_convert = random.randint(1, 10)
        unit_category = random.choice(list(data))

        source_unit, target_unit = random.sample(list(data[unit_category]["units"]), 2)

        guess = quiz_input(
            f"What is {value_to_convert} {source_unit} in {target_unit}? (or 'quit'): "
        )

        if guess is None:
            break

        correct_answer = unit_converter(
            value=value_to_convert,
            unit_category=unit_category,
            source_unit=source_unit,
            target_unit=target_unit,
            data=data,
        )

        if math.isclose(correct_answer, guess, rel_tol=0.04):
            right_answers += 1
            print(f"Correct! Your score is {right_answers}.")

        else:
            print(f"Incorrect! The correct answer was {correct_answer:.6g}.")
            break

    print(f"Game over, {name}! Your final score is {right_answers}.")


def main():
    """Load conversion rates and initialise the quiz."""

    data = load_conversion_rates(conversion_file)

    name = input("What is your name? ")
    print(f"Hello {name}, welcome to the Conversion Rates quiz!")

    quiz(data=data, name=name)


if __name__ == "__main__":
    main()
