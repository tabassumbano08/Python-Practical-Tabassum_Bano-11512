# Name : Tabassum Bano
# ERP-Id : RU-25-11512
# Unit : 04
# Question : 01




# Que : Multi-File Log Analyzer & Report Generator

from datetime import datetime

# Step 1: Create sample server log file
with open("server.log", "w") as file:
    for i in range(1, 21):
        if i % 4 == 0:
            file.write(f"2026-12-18 10:{i}:00 ERROR Database error occurred\n")
        elif i % 3 == 0:
            file.write(f"2026-12-18 10:{i}:00 WARNING Server response is slow\n")
        else:
            file.write(f"2026-12-18 10:{i}:00 INFO Server is running normally\n")

# Step 2: Read and analyze log file
with open("server.log", "r") as file:
    data = file.read()

lines = data.splitlines()

total_lines = len(lines)
total_words = len(data.split())
total_characters = len(data)

info = 0
warning = 0
error = 0

words = {}

for line in lines:
    if "INFO" in line:
        info += 1
    elif "WARNING" in line:
        warning += 1
    elif "ERROR" in line:
        error += 1

    for word in line.split():
        word = word.lower().strip(".,:")
        if word in words:
            words[word] += 1
        else:
            words[word] = 1

# Step 3: Find top 5 frequent words
sorted_words = sorted(words.items(), key=lambda x: x[1], reverse=True)
top_words = sorted_words[:5]

# Step 4: Generate report
with open("report.txt", "w") as file:
    file.write("SERVER LOG ANALYSIS REPORT\n")
    file.write("--------------------------\n")
    file.write(f"Total Lines: {total_lines}\n")
    file.write(f"Total Words: {total_words}\n")
    file.write(f"Total Characters: {total_characters}\n")
    file.write(f"INFO: {info}\n")
    file.write(f"WARNING: {warning}\n")
    file.write(f"ERROR: {error}\n")

    file.write("\nTop 5 Frequent Words:\n")
    for word, count in top_words:
        file.write(f"{word}: {count}\n")

# Step 5: Append execution timestamp
with open("audit.txt", "a") as file:
    file.write("Program executed at: " + str(datetime.now()) + "\n")

print("Log analysis completed successfully!")
print("Check report.txt and audit.txt")
