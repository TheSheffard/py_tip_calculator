# Tip Calculator

This is a simple command-line tip calculator written in Python. It's the first project in the "20 Days of Python" series.

## Description

The Tip Calculator helps you calculate the tip amount, total bill including tip, and the amount each person should pay when splitting the bill among multiple people. It includes input validation to ensure correct data entry.

## Features

- Validates user input for bill amount, tip percentage, and number of people
- Calculates tip amount, total with tip, and per-person cost
- Allows calculating multiple bills in one session
- Handles errors gracefully with user-friendly messages

## Requirements

- Python 3.x

## How to Run

1. Ensure you have Python installed on your system.
2. Navigate to the directory containing `calculator.py`.
3. Run the script using: `python calculator.py`

## Usage

1. Enter the total bill amount (must be greater than 0).
2. Enter the tip percentage (can be 0 or positive).
3. Enter the number of people splitting the bill (must be greater than 0).
4. View the bill summary.
5. Choose to calculate another bill or exit.

## Example

```
Welcome to Dot Com Tip Calculator
====================================
Please enter your total bill: $100
Please enter your tip percentage (e.g., 15 for 15%): 15
How many people are splitting the bill? 4

----------------------------------------
BILL SUMMARY
----------------------------------------
Total Bill: $100.00
Tip (15.0%): $15.00
Total with Tip: $115.00
Number of People: 4
----------------------------------------
EACH PERSON PAYS: $28.75
====================================

Calculate another bill? (yes/no): no

Thank you for using Dot Com Tip Calculator!
```

## License

This project is for educational purposes.