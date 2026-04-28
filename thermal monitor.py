import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# Simulating temperature behavior
# -------------------------------

time = np.arange(0, 200, 1)  # time in seconds

# Base temperature + gradual rise + small fluctuation
base_temp = 30
increase_rate = 0.08
fluctuation = 5 * np.sin(0.1 * time)

temperature = base_temp + (increase_rate * time) + fluctuation

# -------------------------------
# Define safe operating limit
# -------------------------------

safe_limit = 70

# Find where temperature crosses limit
overheat_index = np.where(temperature > safe_limit)

# -------------------------------
# Plotting results
# -------------------------------

plt.figure(figsize=(8,5))

plt.plot(time, temperature, color='blue', label="Device Temperature")

# Mark safe limit
plt.axhline(y=safe_limit, color='red', linestyle='--', label="Safe Limit")

# Highlight overheating points
plt.scatter(time[overheat_index], temperature[overheat_index], color='red')

plt.xlabel("Time (seconds)")
plt.ylabel("Temperature (°C)")
plt.title("Thermal Monitoring Analysis")

plt.legend()
plt.grid()

# Save output (important for resume/GitHub)
plt.savefig("thermal_result.png")

plt.show()

# -------------------------------
# Alert logic
# -------------------------------

if len(overheat_index[0]) > 0:
    print("Warning: Temperature exceeded safe limit!")
    print("First overheat detected at time:", time[overheat_index][0], "seconds")
else:
    print("Temperature within safe operating range.")