# Simple Calculator

A basic calculator with both command-line and web interfaces written in Python.

## Command-Line Usage

Run the script with Python 3:

```bash
python3 calculator.py
```

Follow the prompts to enter two numbers and an operation (+, -, *, /).

## Web Interface Usage

The calculator now includes a web interface using Flask.

### Requirements

- Python 3.x
- Flask (`pip install flask`)

### Running the Web App

```bash
python3 calculator.py
```

Open your browser and go to `http://127.0.0.1:5001/`

Enter numbers, select an operation, and click "Calculate" to see the result.

## Example

### Command-Line
```
Simple Calculator
Operations: +, -, *, /
Enter first number: 5
Enter operation (+, -, *, /): +
Enter second number: 3
Result: 8.0
```

### Web Interface
- Input: 5 + 3
- Output: Result: 8.0

## Features

- Addition (+)
- Subtraction (-)
- Multiplication (*)
- Division (/) with zero division check
- Input validation for numbers
- Clean web UI with CSS styling