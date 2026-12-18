# Intensive Foundations of Computer Science and Programming Formative Assessment

## 🎓 About the Project

This project was developed as part of my formative assessment for the Intensive Foundations of Computer Science and Programming module of my Level 6 Data Science apprenticeship.

The project is a terminal-based Python quiz application focusing on conversions between different units of measurement. The application demonstrates fundamental programming concepts, including modular programming, functions, iteration, conditional logic, input validation and exception handling.

### Features

- Randomly generated unit conversion questions
- Score tracking and end-of-quiz feedback
- Input validation and exception handling
- Conversion rates stored separately from the application logic
- Modular code organised into reusable functions
- Unit testing

## Requirements

- Python 3.14 or later (Python 3.14.8 was used to develop and test this application).
- Git, if cloning the repository.
- No external Python packages are required to run the quiz.
- Pytest is required to run the unit tests and can be installed using the `requirements.txt` file.

## Project Structure

```text
.
├── README.md
├── conftest.py
├── conversion_rates_loader.py
├── data
│   └── conversion_rates.json
├── quiz.py
├── requirements.txt
├── tests
│   ├── test_conversion.py
│   └── test_conversion_rates_loader.py
└── unit_conversion.py
```

## Installation and Setup

### 1. Clone the Repository

Clone the GitHub repository and navigate to the project directory.

```bash
git clone https://github.com/JoshGill17/intensive_foundations_of_computer_science_and_programming_formative_assessment.git
cd intensive_foundations_of_computer_science_and_programming_formative_assessment
```

### 2. Create a Virtual Environment (Optional)

Although the quiz has no external runtime dependencies, a virtual environment is recommended when developing or testing the application to isolate its dependencies from other Python projects.

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

If a virtual environment has been created, activate it using the appropriate command for your operating system.

#### Windows (PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

#### macOS and Linux

```bash
source .venv/bin/activate
```

### 4. Run the Application

```bash
python quiz.py
```

Users on macOS or Linux may need to use `python3` instead of `python` when working outside a virtual environment.

### 5. Deactivate the Virtual Environment

If a virtual environment was created, it can be deactivated once the application has been closed.

```bash
deactivate
```

## User Documentation

### How to Play

1. Enter your name when prompted.
2. Answer the randomly generated unit conversion question by entering a numerical value.
3. Each correct answer increases your score by one.
4. An incorrect answer ends the quiz and displays the correct answer.
5. The final score is displayed when the quiz ends.

Answers are evaluated using a relative tolerance of 4% to account for differences in rounding.

Non-numerical inputs are rejected and the player is prompted to enter another value.

The player can enter `quit` when answering any question to end the quiz.

## Technical Documentation

### Modular Programming

The application is divided into separate Python modules to separate responsibilities and improve readability, maintainability and testability.

| File | Purpose |
| --- | --- |
| `quiz.py` | Question generation, user interaction and score tracking |
| `unit_conversion.py` | Calculation of unit conversions |
| `conversion_rates_loader.py` | Loading conversion data from a JSON file |
| `data/conversion_rates.json` | Storage of measurement categories and conversion factors |
| `conftest.py` | Shared configuration for pytest |
| `requirements.txt` | External dependencies required for testing |

### Functions

| Function | Purpose |
| --- | --- |
| `main()` | Initialises the application and loads the conversion data |
| `quiz()` | Generates questions, evaluates answers and tracks the score |
| `quiz_input()` | Collects and validates user input |
| `unit_converter()` | Calculates the converted value |
| `load_conversion_rates()` | Loads conversion rates into the application |

### Conversion Rates

Conversion rates are stored in a separate JSON file rather than being hardcoded into the application.

Each measurement category contains a base unit and conversion factors relative to that base unit.

This structure allows additional compatible measurement categories and units to be introduced without modifying the core application logic.

The general conversion formula is:

    Converted value = Value × Source factor / Target factor

For example, to convert 5 kilometres into centimetres:

    5 × 1000 / 0.01 = 500,000 centimetres

### Question Generation

Python's `random` module is used to randomly select:

- A numerical value between 1 and 10
- A measurement category
- A source unit
- A target unit

The source and target units are sampled without replacement to ensure that they are different and belong to the same measurement category.

### Input Validation and Exception Handling

A `try-except` statement is used to handle invalid numerical inputs. If a value cannot be converted into a float, the player is prompted to enter another value.

Python's `math.isclose()` function is used to compare the player's answer against the calculated conversion result.

Unit tests for the conversion function and conversion rates loader provide additional verification of the application's underlying functionality.

### Application Entry Point

The application uses a `main()` function and the following conditional statement:

```python
if __name__ == "__main__":
    main()
```

This prevents the quiz from automatically running when the module is imported into another Python file.

Dependencies such as the conversion rates and player's name are passed explicitly to the quiz function rather than being accessed as global variables. This reduces reliance on global variables and improves modularity and testability.

## Testing

Unit testing is used to verify individual components of the application and identify unexpected behaviour.

Separating the conversion calculations from the quiz logic allows individual functions to be tested independently of the user interface.

### Test Structure

| File | Purpose |
| --- | --- |
| `tests/test_conversion.py` | Tests the unit conversion functionality |
| `tests/test_conversion_rates_loader.py` | Tests the loading of conversion rates |
| `conftest.py` | Provides shared test configuration that is automatically discovered by pytest |

### Running the Unit Tests

To run the unit tests, first create and activate a virtual environment using the instructions in the Installation and Setup section.

Install the testing dependencies from the requirements file:

```bash
python -m pip install -r requirements.txt
```

From the root directory of the project, run:

```bash
python -m pytest
```

For more detailed test output, run:

```bash
python -m pytest -v
```

Pytest will automatically discover the test files and report the number of passed and failed tests.

Pytest is only required for testing and is not a dependency of the quiz itself.

## Development Tools and Code Quality

The following tools and conventions were adopted to improve code readability, consistency and maintainability.

- **Visual Studio Code:** Used as the primary development environment.
- **Ruff VS Code extension:** Used for consistent code formatting and linting during development.
- **Google-style docstrings:** Used to document the purpose, arguments and return values of functions where applicable.
- **Pytest:** Used to execute automated unit tests.

Ruff and pytest are development tools and are not required to run the quiz.

## Known Limitations and Future Improvements

### Known Limitations

- Questions are generated randomly without considering their difficulty.
- Conversions between units with substantially different scales can result in extremely large or small numerical answers.
- The relative tolerance remains constant throughout the quiz.
- Special floating-point values, such as `nan` and `inf`, are accepted as numerical inputs but are evaluated as incorrect answers.
- The quiz currently uses a terminal-based interface.
- Conversions are restricted to units within the same measurement category.

## Future Improvements

During the development of this project, I considered implementing a progressive difficulty curve based on successive correct answers.

This could include:

- Requiring answers to a greater degree of precision as the player's score increases.
- Categorising conversions into difficulty levels.
- Introducing more challenging conversions as the quiz progresses.
- Improving input validation to reject non-finite numerical values.
- Developing a graphical user interface (GUI).
- Incorporating visual aids to support understanding of different units of measurement.
- Expanding the range of automated unit tests.

The modular structure of the project also supports the introduction of additional compatible conversion rates through the JSON file without requiring significant changes to the existing application logic.