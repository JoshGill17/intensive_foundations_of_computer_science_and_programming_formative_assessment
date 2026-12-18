# Intensive Foundations of Computer Science and Programming Formative Assessment

## 🎓 About the Project

This project was developed as part of my formative assessment
for the Intensive Foundations of Computer Science and Programming
module of my Level 6 Data Science apprenticeship.

The project is a terminal-based Python quiz application focusing
on conversions between different units of measurement. The
application demonstrates fundamental programming concepts,
including modular programming, functions, iteration, conditional
logic, input validation and exception handling.

### Features

- Randomly generated unit conversion questions
- Score tracking and end-of-quiz feedback
- Input validation and exception handling
- Conversion rates stored separately from the application logic
- Modular code organised into reusable functions
- Unit testing

### Requirements

- Python 3.14 or later (Python 3.14.8 was used to develop
  and test this application)
- No external Python packages are required

## Installation and Setup

### 1. Clone the Repository

Clone the GitHub repository and navigate to the project directory.

```bash
git clone https://github.com/JoshGill17/intensive_foundations_of_computer_science_and_programming_formative_assessment.git
cd intensive_foundations_of_computer_science_and_programming_formative_assessment
```

### 2. Create a Virtual Environment (Optional)

Although the application has no external dependencies, a virtual
environment can be created to isolate the Python environment
from other projects.

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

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

### 5. Deactivate the Virtual Environment

If a virtual environment was created, it can be deactivated
once the application has been closed.

```bash
deactivate
```

## User Documentation

### How to Play

1. Enter your name when prompted.
2. Answer the randomly generated unit conversion question
   by entering a numerical value.
3. Each correct answer increases your score by one.
4. An incorrect answer ends the quiz and displays the
   correct answer.
5. The final score is displayed when the quiz ends.

Answers are accepted within a relative tolerance of 4%
to account for differences in rounding.

Non-numerical inputs are rejected and the player is prompted
to enter another value.

The player can enter `quit` at any point when answering
a question to end the quiz.

## Technical Documentation

### Modular Programming

The application is divided into separate Python modules
to separate responsibilities and improve readability,
maintainability and testability.

| Module | Purpose |
| --- | --- |
| `quiz.py` | Question generation, user interaction and score tracking |
| `unit_conversion.py` | Calculation of unit conversions |
| `conversion_rates_loader.py` | Loading conversion data from a JSON file |

### Functions

| Function | Purpose |
| --- | --- |
| `main()` | Initialises the application |
| `quiz()` | Generates questions, evaluates answers and tracks the score |
| `quiz_input()` | Collects and validates user input |
| `unit_converter()` | Calculates the converted value |
| `load_conversion_rates()` | Loads conversion rates into the application |

### Conversion Rates

Conversion rates are stored in a separate JSON file,
rather than being hardcoded into the application.

Each measurement category contains a base unit and
conversion factors relative to that base unit.

This structure allows additional measurement categories
and units to be introduced without modifying the core
application logic.

The general conversion formula is:

    Converted value = Value × Source factor / Target factor

### Question Generation

Python's `random` module is used to randomly select a
numerical value, measurement category, source unit and
target unit.

The source and target units are sampled without replacement
to ensure that they are different.

### Input Validation

A `try-except` statement is used to handle invalid numerical
inputs. If a value cannot be converted into a float, the
player is prompted to enter another value.

Python's `math.isclose()` function is used to compare the
player's answer against the calculated conversion result.

### Application Entry Point

The application uses a `main()` function and the following
conditional statement:

```python
if __name__ == "__main__":
    main()
```

This prevents the quiz from automatically running when
the module is imported into another Python file.

Dependencies such as the conversion rates and player's name
are passed explicitly to the quiz function rather than
being accessed as global variables.

## Testing

Unit testing is used to verify individual components of
the application and identify unexpected behaviour.

Separating the conversion calculations from the quiz logic
allows individual functions to be tested independently.

## Development Tools and Code Quality

- **Visual Studio Code:** Used as the primary development
  environment.
- **Ruff VS Code extension:** Used for consistent code
  formatting and linting during development.
- **Google-style docstrings:** Used to document functions,
  their arguments and return values where applicable.

Ruff is a development tool and is not required to run
the application.