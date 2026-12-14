# Dice Rolling Simulation

A small Python program that simulates rolling two six-sided dice and visualizes how often each possible total occurs.

## Requirements

- Python 3
- Matplotlib

Install Matplotlib if needed:

```bash
python -m pip install matplotlib
```

## Run

From the project directory, run:

```bash
python dice.py
```

When prompted, enter a positive whole number for how many times to roll the dice. The program validates the input and asks again if it is invalid.

## How it works

1. Each simulated roll generates two random values from 1 through 6 and adds them. Possible totals range from 2 to 12.
2. The program counts how many times each total appears across the requested number of rolls.
3. It prints each total's count and percentage, then reports the most- and least-frequent totals for that run.
4. Matplotlib displays a bar chart of the counts, with totals on the x-axis and frequencies on the y-axis.

Because the rolls are random, results and chart frequencies vary each time the program runs.
