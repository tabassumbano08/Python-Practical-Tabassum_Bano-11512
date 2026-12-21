# Name : Tabassum Bano
# ERP-Id : RU-25-11512
# Unit : 04
# Question : 03




# Que : NumPy Numerical Weather/Sales Matrix Analyzer Array Creation, Indexing, Slicing, Reshaping & Broadcasting

import numpy as np

# Step 1: Create 120 random values
data = np.random.randint(10, 100, 120)

# Step 2: Reshape into 30 days and 4 cities
matrix = data.reshape(30, 4)

print("30 Days Data:")
print(matrix)

# Step 3: Weekly view
weekly = matrix.reshape(3, 10, 4)

print("\nWeekly Data:")
print(weekly)

# Step 4: Row-wise statistics
print("\nRow-wise Sum:")
print(np.sum(matrix, axis=1))

print("\nRow-wise Mean:")
print(np.mean(matrix, axis=1))

print("\nRow-wise Standard Deviation:")
print(np.std(matrix, axis=1))

# Step 5: Column-wise statistics
print("\nColumn-wise Sum:")
print(np.sum(matrix, axis=0))

print("\nColumn-wise Mean:")
print(np.mean(matrix, axis=0))

print("\nColumn-wise Standard Deviation:")
print(np.std(matrix, axis=0))

print("\nMaximum Value Index for Each City:")
print(np.argmax(matrix, axis=0))

# Step 6: Extract specific week and store
print("\nFirst Week Data:")
print(weekly[0])

print("\nSecond Store Data:")
print(matrix[:, 1])

# Step 7: Find outliers above 90th percentile
limit = np.percentile(matrix, 90)

outliers = matrix[matrix > limit]

print("\n90th Percentile:", limit)
print("Outliers:")
print(outliers)

# Step 8: Broadcasting - percentage share
column_sum = np.sum(matrix, axis=0)

percentage = (matrix / column_sum) * 100

print("\nPercentage Share:")
print(percentage)

# Step 9: Apply 5% tax
tax_data = matrix * 1.05

print("\nData After 5% Tax:")
print(tax_data)

# Step 10: Replace invalid values using median
matrix = matrix.astype(float)

matrix[0, 0] = np.nan
matrix[1, 1] = np.nan

for i in range(4):
    median = np.nanmedian(matrix[:, i])
    matrix[np.isnan(matrix[:, i]), i] = median

print("\nData After Replacing Missing Values:")
print(matrix)
