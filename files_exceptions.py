
try:
    f = open("marks.csv")
    print(f.read())
    f.close()
except FileNotFoundError:
    print("File not found")


marks = ["85", "seventy", "92", "", "67"]
good = []

for m in marks:
    try:
        good.append(int(m))
    except ValueError:
        print("Skipping bad value:", m)

print(good)   


average = sum(good) / len(good)

with open("report.txt", "w") as f:
    f.write("Marks: " + str(good) + "\n")
    f.write("Average: " + str(average) + "\n")

print("Saved")