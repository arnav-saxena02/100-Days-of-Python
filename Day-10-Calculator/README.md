# Day 10 · Calculator

Keep `art.py` beside `main.py` and run `python main.py`. Choose +, -, * or / and enter two numbers when prompted. Use a nonzero divisor.

Try 4 × 8, enter yes, then add 10. The result is 42. Enter no to start fresh or press Ctrl+C to quit.

I used a dictionary to match each symbol to a function. The inner loop carries the latest result forward. Leaving it returns to the outer loop, which asks for a fresh first number.

[Back to the tracker](../README.md)
