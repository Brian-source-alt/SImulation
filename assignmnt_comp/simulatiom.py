import random

# Parameters
days = 7                 # Number of days to simulate
rain_probability = 0.3    # 30% chance of rain (0.3)
rain_count = 0           # Counter to track total rainy days

print(f"Rainfall Simulation for {days} Days:")
print("-" * 30)

for day in range(1, days + 1):
    # Generate a random number between 0 and 1
    # If the number is less than 0.3, it "rains"
    if random.random() < rain_probability:
        print(f"Day {day}: Rain 🌧️")
         rain_count += 1
    else:
        print(f"Day {day}: No Rain ☀️")
         #rain_count += 1
print("-" * 30)
print(f"Total rainy days: {rain_count}")






