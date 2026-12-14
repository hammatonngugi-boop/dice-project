
import random
import matplotlib.pyplot as plt


# 1. Function to roll two dice
def roll_dice():
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)

    return die1 + die2


# 2. Get number of rolls from user
while True:
    try:
        rolls = int(input("How many times should we roll the dice? "))

        if rolls > 0:
            break
        else:
            print("Please enter a number greater than zero.")

    except ValueError:
        print("Invalid input! Please enter a whole number.")


# 3. Create dictionary to store results
counts = {}

for number in range(2, 13):
    counts[number] = 0


# 4. Simulate dice rolling
print("\nRolling the dice...")

for i in range(rolls):
    result = roll_dice()
    counts[result] += 1


# 5. Calculate percentages
print("\n====== SIMULATION RESULTS ======")

for number, count in counts.items():
    percentage = (count / rolls) * 100

    print(f"Total {number}: {count} times ({percentage:.2f}%)")


# 6. Find highest and lowest frequencies
highest = max(counts, key=counts.get)
lowest = min(counts, key=counts.get)

print("\n====== STATISTICS ======")

print("Most frequent total:", highest)
print("Occurrences:", counts[highest])

print("Least frequent total:", lowest)
print("Occurrences:", counts[lowest])


# 7. Create a bar chart
totals = list(counts.keys())
frequencies = list(counts.values())

plt.bar(totals, frequencies)

plt.title("Dice Rolling Simulation")
plt.xlabel("Sum of Two Dice")
plt.ylabel("Frequency")

plt.xticks(range(2, 13))
plt.grid(axis="y", alpha=0.3)

# Add frequency labels above bars
for total, frequency in zip(totals, frequencies):
    plt.text(total, frequency, str(frequency),
             ha="center", va="bottom")

plt.tight_layout()
plt.show()


print("\nSimulation completed successfully!")







