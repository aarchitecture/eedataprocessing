from math import log
import matplotlib.pyplot as plt

data = {
    0: [0.32, 0.36, 0.39, 0.43, 0.49],
    1: [0.38, 0.43, 0.49, 0.63, 0.63],
    2: [0.45, 0.50, 0.57, 0.72, 0.72],
    3: [0.53, 0.59, 0.66, 0.78, 0.78],
    4: [0.58, 0.64, 0.70, 0.81, 0.81],
}

slope = -0.00761429
intercept = 0.839048

weeks = []
means = []
concentrations = []
ln_concentrations = []
print(f"{'Week':<8}{'Mean A520':<14}"
      f"{'[AA] (ug/mL)':<17}{'ln([AA])':<12}")
for week, values in data.items():
    mean = sum(values) / len(values)
    concentration = (intercept - mean) / abs(slope)
    ln_concentration = log(concentration)

    weeks.append(week)
    means.append(mean)
    concentrations.append(concentration)
    ln_concentrations.append(ln_concentration)

    print(f"{week:<8}{mean:<14.3f}"
          f"{concentration:<17.2f}{ln_concentration:<12.4f}")

plt.figure(figsize=(8, 5))
plt.scatter(weeks, ln_concentrations, label="Measured data")
plt.plot(weeks, ln_concentrations, "--", label="Guide to the eye")
plt.xlabel("Storage time (weeks)")
plt.ylabel("ln([AA]) (µg/mL)")
plt.title("Ascorbic acid concentration vs storage time")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()

plt.savefig("figure3.png", dpi=300)
