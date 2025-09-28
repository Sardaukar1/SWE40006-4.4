import random
import sys

def roll_dice(num_dice=2, sides=6):
    rolls = [random.randint(1, sides) for _ in range(num_dice)]
    return rolls

def main():
    # Default values
    num_dice = 2
    sides = 6

    if len(sys.argv) >= 2:
        try:
            num_dice = int(sys.argv[1])
        except ValueError:
            print("Invalid number of dice, using default 2.")
    if len(sys.argv) >= 3:
        try:
            sides = int(sys.argv[2])
        except ValueError:
            print("Invalid number of sides, using default 6.")

    rolls = roll_dice(num_dice, sides)
    print(f"Rolling {num_dice} d{sides}...")
    print("Results:", ", ".join(map(str, rolls)))

if __name__ == "__main__":
    main()
