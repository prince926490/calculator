#!/usr/bin/env python3
"""
Simple Calculator Web App
A basic web calculator using Flask that performs addition, subtraction, multiplication, and division.
"""

import math
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculator():
    result = None
    if request.method == 'POST':
        try:
            num1 = float(request.form['num1'])
            op = request.form['operation']
            num2 = request.form.get('num2', '')

            if op in ['+', '-', '*', '/', '^']:
                num2 = float(num2)
                if op == '+':
                    result = num1 + num2
                elif op == '-':
                    result = num1 - num2
                elif op == '*':
                    result = num1 * num2
                elif op == '/':
                    result = num1 / num2 if num2 != 0 else "Error: Division by zero"
                elif op == '^':
                    result = math.pow(num1, num2)
            elif op == 'sqrt':
                result = math.sqrt(num1) if num1 >= 0 else "Error: Square root of negative number"
            elif op == 'square':
                result = num1 ** 2
            elif op == 'reciprocal':
                result = 1 / num1 if num1 != 0 else "Error: Division by zero"
            elif op == 'sin':
                result = math.sin(num1)
            elif op == 'cos':
                result = math.cos(num1)
            elif op == 'tan':
                result = math.tan(num1)
            elif op == 'log10':
                result = math.log10(num1) if num1 > 0 else "Error: Logarithm domain error"
            elif op == 'ln':
                result = math.log(num1) if num1 > 0 else "Error: Logarithm domain error"
            elif op == 'exp':
                result = math.exp(num1)
            elif op == 'factorial':
                integer_value = int(num1)
                if num1 >= 0 and num1 == integer_value:
                    result = math.factorial(integer_value)
                else:
                    result = "Error: Factorial requires a non-negative integer"
            elif op == 'abs':
                result = abs(num1)
            else:
                result = "Error: Invalid operation"
        except ValueError:
            result = "Error: Invalid input. Please enter valid numbers."
        except OverflowError:
            result = "Error: Number too large"

    return render_template('index.html', result=result)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5001, debug=True)