import csv
import json

good = []
bad = 0

try:
    with open("marks.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                good.append({"name": row["name"].strip(), "mark": int(row["mark"])})
            except ValueError:
                bad += 1
                print("Skipping bad row:", row)
except FileNotFoundError:
    print("marks.csv not found. Create it in the project folder.")
    raise SystemExit

marks = [s["mark"] for s in good]
print("Average:", sum(marks) / len(marks))
print("Highest:", max(marks))

report = {
    "students": good,
    "average": sum(marks) / len(marks),
    "highest": max(marks),
    "bad_rows": bad,
}

with open("report.json", "w", encoding="utf-8") as f:
    json.dump(report, f, indent=2)

print("report.json written")