# Name: Vikash Kumar
# Roll Number / ERP: RU-25-11597
# Unit: 4
# Question Number: 4.2


import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from statistics import mean

records = [
    {"ID": 1, "Name": "Aman", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": 2, "Name": "Riya", "Branch": "IT", "Score": 76, "Status": "Pass"},
    {"ID": 3, "Name": "Karan", "Branch": "CSE", "Score": 59, "Status": "Fail"},
    {"ID": 4, "Name": "Neha", "Branch": "ECE", "Score": 91, "Status": "Pass"},
    {"ID": 5, "Name": "Rahul", "Branch": "IT", "Score": 67, "Status": "Pass"},
    {"ID": 6, "Name": "Priya", "Branch": "CSE", "Score": 82, "Status": "Pass"},
    {"ID": 7, "Name": "Vikash Kumar", "Branch": "CSE", "Score": 95, "Status": "Pass"},
    {"ID": 8, "Name": "Ankit", "Branch": "ECE", "Score": 48, "Status": "Fail"},
    {"ID": 9, "Name": "Pooja", "Branch": "IT", "Score": 73, "Status": "Pass"},
    {"ID": 10, "Name": "Deepak", "Branch": "ECE", "Score": 85, "Status": "Pass"}
]

fields = ["ID", "Name", "Branch", "Score", "Status"]
with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(records)

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

threshold = float(input("Enter minimum score threshold (default 60): ") or 60)
cleaned = [row for row in data if row["Score"] >= threshold]

groups = defaultdict(list)
for row in data:
    groups[row["Branch"]].append(row["Score"])

print("\nSUMMARY BY BRANCH")
for branch, scores in groups.items():
    print(branch, "Mean:", round(mean(scores), 2),
          "Min:", min(scores), "Max:", max(scores), "Count:", len(scores))

with open("students.json", "w", encoding="utf-8") as file:
    json.dump(cleaned, file, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

html_rows = "\n".join(
    "<tr>" + "".join(f"<td>{row[field]}</td>" for field in fields) + "</tr>"
    for row in cleaned
)
html = f"""<!DOCTYPE html>
<html><head><title>Student Report</title>
<style>
body {{ font-family: Arial; margin: 30px; }}
table {{ border-collapse: collapse; width: 80%; }}
th, td {{ border: 1px solid #777; padding: 8px; text-align: left; }}
th {{ background: #dce8f5; }}
tr:nth-child(even) {{ background: #f2f2f2; }}
</style></head><body>
<h2>Student Score Report (Threshold: {threshold})</h2>
<table><tr>{''.join(f'<th>{f}</th>' for f in fields)}</tr>
{html_rows}</table></body></html>"""
with open("students.html", "w", encoding="utf-8") as file:
    file.write(html)

print(f"\nTotal records: {len(data)}")
print(f"Records meeting threshold: {len(cleaned)}")
print("Created: students.csv, students.json, students.xml, students.html")
