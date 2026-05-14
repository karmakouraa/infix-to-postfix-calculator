Infix To Postfix Calculator
A desktop calculator built with Python and Tkinter that evaluates mathematical expressions by converting them from infix notation to postfix (Reverse Polish Notation). It displays a step-by-step breakdown of both the conversion and evaluation processes.

Features

Evaluates infix expressions including +, -, *, /, ^, and parentheses
Converts infix to postfix notation using the Shunting-Yard algorithm
Displays the resulting postfix expression
Shows a detailed, scrollable step-by-step trace of:

The infix → postfix conversion (token, stack state, current postfix output, action taken)
The postfix evaluation (token, stack state, operation performed)


Handles operator precedence and right-associativity for ^
Guards against division by zero


Requirements

Python 3.x
Tkinter (included in the Python standard library)

No third-party packages are required.

Installation

Clone or download this repository.
Ensure Python 3 is installed on your machine.
Tkinter is bundled with most Python distributions. If it's missing, install it via your package manager:

bash   # Ubuntu / Debian
   sudo apt-get install python3-tk

   # macOS (via Homebrew)
   brew install python-tk

Usage
Run the script from the terminal:
bashpython calculator.py
The GUI window will open. Type an infix expression into the input field and click Calculate.
Example Expressions
Infix ExpressionPostfix ResultValue3 + 4 * 23 4 2 * +11.0(3 + 4) * 23 4 + 2 *14.02 ^ 3 + 12 3 ^ 1 +9.0(10 - 2) / (2 + 2)10 2 - 2 2 + /2.0

Note: The calculator currently supports non-negative integers as operands.


Project Structure
calculator.py          # Main application file
README.md              # This file
Class Overview
ClassResponsibilityCheckParenthesesValidates that parentheses in the expression are balancedInfixToPostfixConverts an infix expression to postfix using the Shunting-Yard algorithm; optionally records each stepPostfixEvaluationEvaluates a postfix expression using a stack; optionally records each step

Operator Precedence
OperatorPrecedenceAssociativity^3 (highest)Right*, /2Left+, -1 (lowest)Left
