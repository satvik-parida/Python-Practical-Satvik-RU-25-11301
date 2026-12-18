# Name: Satvik
# Roll Number: RU-25-11301
# Unit: 4 (File Handling & NumPy)
# Question Number: 4.3 - NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

np.set_printoptions(precision=2, suppress=True, linewidth=110)
rng = np.random.default_rng(42)

stores = ["Delhi", "Mumbai", "Chennai", "Kolkata"]

# 1D array of 120 values (30 days x 4 stores), reshaped to a matrix
data1d = rng.uniform(100, 500, size=120)
data1d[[5, 40, 77]] = np.nan          # simulate invalid readings
matrix = data1d.reshape(30, 4)
weekly = data1d[:120].reshape(3, 10, 4)   # (3, 10, 4) view: 3 blocks of 10 days

print("Shape of matrix:", matrix.shape, "| weekly view:", weekly.shape)

# Replace invalid values (NaN) with the column (store) median
col_median = np.nanmedian(matrix, axis=0)
mask = np.isnan(matrix)
matrix = np.where(mask, col_median, matrix)    # broadcasting of (4,) over (30, 4)
print("\nInvalid values replaced:", int(mask.sum()))

# Row-wise (per day) and column-wise (per store) statistics
print("\nColumn-wise (per store)")
print("  sum   :", matrix.sum(axis=0))
print("  mean  :", matrix.mean(axis=0))
print("  std   :", matrix.std(axis=0))
print("  argmax (best day index):", matrix.argmax(axis=0))
print("\nRow-wise (first 5 days)")
print("  sum   :", matrix.sum(axis=1)[:5])
print("  mean  :", matrix.mean(axis=1)[:5])
print("  argmax (best store):", [stores[i] for i in matrix.argmax(axis=1)[:5]])

# Slicing
weekly = matrix.reshape(3, 10, 4)
print("\nBlock 2, store Mumbai (10 days):", weekly[1, :, 1])
print("Last 7 days, first two stores:\n", matrix[-7:, :2])

# Boolean indexing: outliers above the 90th percentile
p90 = np.percentile(matrix, 90)
outliers = matrix[matrix > p90]
print(f"\n90th percentile = {p90:.2f}; outliers ({outliers.size}):", np.sort(outliers))

# Broadcasting: percentage share per day and 18% tax
share = matrix / matrix.sum(axis=1, keepdims=True) * 100
print("\nPercentage share of each store on day 1:", share[0])
with_tax = matrix * 1.18
print("First day with 18% tax:", with_tax[0])

# Normalisation (z-score) per store via broadcasting
z = (matrix - matrix.mean(axis=0)) / matrix.std(axis=0)
print("Z-score mean per store (~0):", z.mean(axis=0))
