# Parameters
population = 100      # Starting number of plants
growth_rate = 0.1     # 10% growth rate (0.1)
years = 10            # Duration of the simulation

print(f"Yearly Population Growth (Starting at {population}):")
print("-" * 45)

for year in range(1, years + 1):
    # Apply the formula: Next = Current * (1 + Rate)
    population = population * (1 + growth_rate)
    
    # We use round() because you can't have half a plant!
    print(f"Year {year}: {round(population)} plants")

print("-" * 45)
print(f"Final population after {years} years: {round(population)}")

