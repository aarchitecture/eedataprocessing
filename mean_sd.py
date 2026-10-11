from math import sqrt
data = {
    0: [0.32, 0.36, 0.39, 0.43, 0.49],
    1: [0.38, 0.43, 0.49, 0.63, 0.63],
    2: [0.45, 0.50, 0.57, 0.72, 0.72],
    3: [0.53, 0.59, 0.66, 0.78, 0.78],
    4: [0.58, 0.64, 0.70, 0.81, 0.81],
}

print(f"{'Week':<6}{'Mean':<12}{'SD':<12}")

for week, values in data.items():
    n = len(values)

    mean = sum(values) / n

    variance = sum((x - mean) ** 2 for x in values) / (n - 1)
    sd = sqrt(variance)
    print(f"{week:<6}{mean:<12.3f}{sd:<12.4f}")
