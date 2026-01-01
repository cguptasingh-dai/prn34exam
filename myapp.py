
import csv

f = open("tips.csv", "r")
reader = csv.reader(f)

header = next(reader)
row = next(reader)

print("Tips  Record:")
for i in range(len(header)):
    print(header[i], ":", row[i])

f.close()

