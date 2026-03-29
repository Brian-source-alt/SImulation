import random

# Parameters
rolls = 20
target_number = 6
count_sixes = 0

print(f"Rolling a dice {rolls} times:")

for roll in range(1, rolls + 1):
    # Generate a random integer between 1 and 6
    result = random.randint(1, 6)
    
    if result == target_number:
        count_sixes += 1
        print(f"Roll {roll}: {result} (Target hit!)")
    else:
        print(f"Roll {roll}: {result}")

print(f"\nTotal number of {target_number}s rolled: {count_sixes}")


