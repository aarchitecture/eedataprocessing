from math import log

data = {
    0: [0.32, 0.36, 0.39, 0.43, 0.49],
    1: [0.38, 0.43, 0.49, 0.63, 0.63],
    2: [0.45, 0.50, 0.57, 0.72, 0.72],
    3: [0.53, 0.59, 0.66, 0.78, 0.78],
    4: [0.58, 0.64, 0.70, 0.81, 0.81],
}

slope_cal = -0.00761429
intercept_cal = 0.839048

weeks = []
ln_concentrations = []

for week, values in data.items():
    mean_absorbance = sum(values) / len(values)
    concentration = (
        intercept_cal - mean_absorbance
    ) / abs(slope_cal)

    weeks.append(week)
    ln_concentrations.append(log(concentration))

n = len(weeks)
mean_x = sum(weeks) / n
mean_y = sum(ln_concentrations) / n

ss_xx = sum((x - mean_x) ** 2 for x in weeks)
ss_yy = sum((y - mean_y) ** 2 for y in ln_concentrations)
ss_xy = sum(
    (x - mean_x) * (y - mean_y)
    for x, y in zip(weeks, ln_concentrations)
)

slope = ss_xy / ss_xx
intercept = mean_y - slope * mean_x

r = ss_xy / (ss_xx * ss_yy) ** 0.5
r_squared = r ** 2

print(f"Regression equation: y = {slope:.6f}x + {intercept:.6f}")
print(f"Slope: {slope:.6f}")
print(f"Intercept: {intercept:.6f}")
print(f"R^2: {r_squared:.6f}")
