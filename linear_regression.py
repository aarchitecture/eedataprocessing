concentration = [0, 20, 40, 60, 80, 100]
absorbance = [0.82, 0.72, 0.50, 0.43, 0.20, 0.08]

n = len(concentration)

mean_x = sum(concentration) / n
mean_y = sum(absorbance) / n

ss_xx = sum((x - mean_x) ** 2 for x in concentration)
ss_yy = sum((y - mean_y) ** 2 for y in absorbance)
ss_xy = sum(
    (x - mean_x) * (y - mean_y)
    for x, y in zip(concentration, absorbance)
)

slope = ss_xy / ss_xx
intercept = mean_y - slope * mean_x

r = ss_xy / (ss_xx * ss_yy) ** 0.5
r_squared = r ** 2

print(f"Regression equation: y = {slope:.6f}x + {intercept:.6f}")
print(f"Slope: {slope:.6f}")
print(f"Intercept: {intercept:.6f}")
print(f"R^2: {r_squared:.6f}")
