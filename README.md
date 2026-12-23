Student Data Toolkit

Project Description

Student Data Toolkit is a simple Python utility package that provides reusable functions for basic text and numerical operations.

Features

1. "count_words()" – Counts the number of words in a sentence.
2. "find_maximum()" – Finds the largest number in a list.
3. "filter_even()" – Extracts even numbers from a list.

Project Structure

student-data-toolkit/
├── data_tools/
│   ├── __init__.py
│   └── operations.py
├── tests/
│   └── test_operations.py
├── README.md
├── requirements.txt
└── .gitignore

Installation

Install the required dependency:

pip install -r requirements.txt

Usage

from data_tools.operations import count_words, find_maximum, filter_even

print(count_words("Python is easy"))
print(find_maximum([10, 20, 30]))
print(filter_even([1, 2, 3, 4, 5, 6]))

Testing

Run unit tests using:

python -m pytest -v

Technologies Used

- Python
- Pytest
- Git
- GitHub

Author

## Author
HasiniVutukuru

## Test Coverage
The project includes 12 unit tests covering:
- Normal inputs
- Empty inputs
- Extra spaces
- Decimal values
- Invalid input types
- Even and odd numbers